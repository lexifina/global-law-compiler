-- proof-id: pf-6bae4d5da6de
import SeqFaults
import DateFaults
/-!
# Italy: numbered lists and dates that depart from the plain order

27 of the 1640 theorems are the proof of a published error record. The other 1613 were each compared with the held
text of the provision named above them. In 759 the numbers are printed as stated and the law itself explains the
repeat or the gap: a true statement about the printed numbering, not a fault. In 139 they are printed as stated and
the held text does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 715 are withdrawn: the list had been read wrongly from the text, so the
statement says nothing about the law. The withdrawn and the explained ones were first sorted by rule. Then each was
read once, in the provision named above it, from an extract of the held text at the places concerned, and the full
text was opened where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where
a comment only counts further provisions, those were sorted by rule. In 19 the list was corrected against the text;
the comment says how. Where one theorem stands for several provisions, the comment names one of the strongest class
and counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefIT
open SeqFaults DateFaults

/-! ## Carried by a published error record (27)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record b47a7308628410812290ad476ece: normativa/decreto-legge/2008/200#ann:1-5
theorem date_1893_6_31 : NoSuchDate 1893 6 31 30 := noSuchDate (by decide)
-- error record 1aabe76d6744f5fb80a8624933f8: normativa/legge/1927/985#art:2
-- The same date or numbering is also at normativa/decreto-legge/2008/200#ann:1-16, which this record does not cover.
-- error record r:4533cb466506a018392541db5a20ca13: normativa/decreto-legge/2008/200#ann:1-16
theorem date_1919_2_29 : NoSuchDate 1919 2 29 28 := noSuchDate (by decide)
-- error record r:02a7ccd011d14ec9290729313e800897: normativa/decreto-legge/2008/200#ann:1-55
theorem date_1939_6_31 : NoSuchDate 1939 6 31 30 := noSuchDate (by decide)
-- error record r:725bf728c587e472be8dc652333ea091: normativa/decreto-legislativo/2000/267#art:259
theorem date_2022_2_29 : NoSuchDate 2022 2 29 28 := noSuchDate (by decide)
-- error record r:725bf728c587e472be8dc652333ea091: normativa/decreto-legislativo/2000/267#art:259
theorem date_2023_2_29 : NoSuchDate 2023 2 29 28 := noSuchDate (by decide)
-- error record b36cf7c9224f7c22c0c4c314cd8a: normativa/decreto-legislativo/2003/71#art:4
theorem date_1992_9_31 : NoSuchDate 1992 9 31 30 := noSuchDate (by decide)
-- error record 50ee5dee4d19fc08ee5c49f872c8: normativa/decreto/2001/455#pre~2
theorem date_1999_2_29 : NoSuchDate 1999 2 29 28 := noSuchDate (by decide)
-- error record 033de9d9dac16be444708558470f: normativa/dpr/1949/1151#art:1
theorem date_1938_9_31 : NoSuchDate 1938 9 31 30 := noSuchDate (by decide)
-- error record e4b5e336d10ce0e5b415dd789617: normativa/dpr/1949/688#regolamento-della-cassa-integrativa:di/art:17
theorem date_1895_2_31 : NoSuchDate 1895 2 31 28 := noSuchDate (by decide)
-- error record 9c4df3b42656ff4a1a3f5199ba00: normativa/dpr/1950/703#art:1
theorem date_1950_4_31 : NoSuchDate 1950 4 31 30 := noSuchDate (by decide)
-- error record bec81bf82f6398bccd66e92b38ec: normativa/dpr/1951/1366#statuto-dell-ente-autonomo-della-fiera:di/art:1
theorem date_1936_11_31 : NoSuchDate 1936 11 31 30 := noSuchDate (by decide)
-- error record 1a597018811b9a86a4d5538a3ac0: normativa/dpr/1951/1626#art:1
theorem date_1951_6_31 : NoSuchDate 1951 6 31 30 := noSuchDate (by decide)
-- error record c298b8ef3dd692eb8662f0f1ea5c: normativa/dpr/1952/2595#art:1
theorem date_1952_2_31 : NoSuchDate 1952 2 31 29 := noSuchDate (by decide)
-- error record 00593594ae700ee51e4d7a5b324c: normativa/dpr/1959/1204#art:1
theorem date_1924_9_31 : NoSuchDate 1924 9 31 30 := noSuchDate (by decide)
-- error record 0dbe4dd431f740a5f09c0700c14c: normativa/dpr/1960/1098#concordato:23/maggio:1946/art:31
theorem date_1924_11_31 : NoSuchDate 1924 11 31 30 := noSuchDate (by decide)
-- error record b441906ea8410ae638c45cdae405: normativa/dpr/1960/2011#art:18
theorem date_1947_4_31 : NoSuchDate 1947 4 31 30 := noSuchDate (by decide)
-- error record 5c714b841ae11d5ad6e2774ae5b9: normativa/dpr/1961/1514#pre~2
theorem date_1944_9_31 : NoSuchDate 1944 9 31 30 := noSuchDate (by decide)
-- error record a93957a1cea705bd5038724097a4: normativa/dpr/1963/447#art:1
theorem date_1962_2_29 : NoSuchDate 1962 2 29 28 := noSuchDate (by decide)
-- error record 0948bbd1113ac88e21e88b15d8a8: normativa/dpr/1964/1675#sig
theorem date_1964_9_31 : NoSuchDate 1964 9 31 30 := noSuchDate (by decide)
-- error record 7b4e7430108760e64aba1d4080e5: normativa/dpr/1965/72#art:1
theorem date_1965_2_31 : NoSuchDate 1965 2 31 28 := noSuchDate (by decide)
-- error record 852c857c11e87fa4785164d3b377: normativa/dpr/1965/742#sig
theorem date_1965_6_31 : NoSuchDate 1965 6 31 30 := noSuchDate (by decide)
-- error record 1b5ed7e4cedfaee1b59e393eb6d9: normativa/dpr/1975/772#art:1
theorem date_1967_11_31 : NoSuchDate 1967 11 31 30 := noSuchDate (by decide)
-- error record 1a3f09b583aa9cf8c4301e94855c: normativa/dpr/1988/177#art:24
-- error record x:43c15db1d50e3ae2c55d10d0e16c: normativa/dpr/1988/177#art:24
theorem date_1979_2_29 : NoSuchDate 1979 2 29 28 := noSuchDate (by decide)
-- error record 24bf65db4f263b0c2c15a1865856: normativa/dpr/2000/396#art:109
theorem date_1912_6_31 : NoSuchDate 1912 6 31 30 := noSuchDate (by decide)
-- error record 25d80e80c621c7e4e4d6801b7a5f: normativa/legge/1961/1500#sig
theorem date_1961_11_31 : NoSuchDate 1961 11 31 30 := noSuchDate (by decide)
-- normativa/dpcm/2011/231#pre~2 (and 1 more)
-- error record b12fcbc69e7906855a38f0ac0c36: normativa/dpcm/2011/231#pre~2
-- error record x:ece8cde3a888d88bc21c2a0104f5: normativa/dpcm/2011/231#art:1
theorem date_2005_6_31 : NoSuchDate 2005 6 31 30 := noSuchDate (by decide)
-- normativa/dpr/1994/363#art:6
-- error record cccfb4e780e7f60239e44d674c8a: normativa/dpr/1994/363#art:6
theorem date_1993_2_29 : NoSuchDate 1993 2 29 28 := noSuchDate (by decide)

/-! ## Printed twice, and not explained by the text (30)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_f35bde2c049e : RepeatDefect [(1, 31), (31, 31)]
    [(30, 31)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_a7693f21c6fe : RepeatDefect [(1, 8), (8, 11)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_7175f756081f : RepeatDefect [(1, 3), (5, 5), (7, 10), (10, 11)]
    [(7, 10)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e5eae550a997 : RepeatDefect [(1, 18), (22, 22), (22, 23)]
    [(18, 22)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_3953ac87c5a7 : RepeatDefect [(1, 15), (15, 19)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_f0938464d9d0 : RepeatDefect [(2, 2), (2, 3)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_654c974c9054 : RepeatDefect [(1, 2), (2, 2)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_04f7a13d95dd : RepeatDefect [(1, 2), (2, 4)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_bd15908a86ae : RepeatDefect [(2, 2), (2, 5)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_5a743342b892 : RepeatDefect [(2, 3), (3, 7)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_55fb2874f1a2 : RepeatDefect [(2, 2), (2, 7)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_963399ad0559 : RepeatDefect [(1, 5), (5, 6)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_ccf2a9470bf7 : RepeatDefect [(2, 6), (6, 6)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_229688a0c591 : RepeatDefect [(1, 3), (3, 3)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_1539bd3244a7 : RepeatDefect [(1, 1), (3, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_117705a1f138 : RepeatDefect [(1, 5), (5, 7)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_29f41d9e450c : RepeatDefect [(1, 8), (10, 20), (20, 21)]
    [(18, 20)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_fb899fd1f974 : RepeatDefect [(1, 2), (2, 2), (4, 14)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_9c7c3681030f : RepeatDefect [(1, 4), (6, 6), (6, 20)]
    [(4, 6)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_c09ffc69e6b0 : RepeatDefect [(2, 3), (3, 5)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_4cd336c333a1 : RepeatDefect [(1, 1), (5, 5), (7, 10), (12, 21), (21, 21), (23, 27)]
    [(15, 21)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e06c07b0ab87 : RepeatDefect [(4, 4), (4, 5)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_075d8ec680a4 : RepeatDefect [(1, 1), (3, 3), (3, 10)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_8f6ddf5e2c54 : RepeatDefect [(1, 21), (21, 21)]
    [(20, 21)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_8667e8f9eec7 : RepeatDefect [(1, 11), (13, 13), (13, 36)]
    [(11, 13)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_12bde8579363 : RepeatDefect [(1, 3), (3, 3), (6, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_a91950fad645 : RepeatDefect [(1, 7), (7, 20)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_e646bb6c7a44 : RepeatDefect [(1, 2), (2, 67)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_adb64ee786fe : RepeatDefect [(1, 2), (2, 59)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_38594e0217e8 : RepeatDefect [(1, 32), (34, 35), (37, 42), (42, 42), (44, 47)]
    [(39, 42)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (105)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_53c32f7c25b5 : JumpDefect [(1, 23), (26, 33)]
    [(22, 23, 26)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_60af2278c9f6 : JumpDefect [(1, 10), (13, 13), (15, 19)]
    [(9, 10, 13), (10, 13, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0ccc73719f4c : JumpDefect [(1, 7), (9, 11)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5ac337c1c1a3 : JumpDefect [(1, 20), (23, 24)]
    [(19, 20, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_88d63f298cd1 : JumpDefect [(1, 15), (17, 21)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dcaf830ef0b5 : JumpDefect [(1, 2), (4, 6)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0fe3aa951bae : JumpDefect [(1, 17), (19, 19)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_294ff2ac8a65 : JumpDefect [(1, 21), (23, 23)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_45d7891cbf08 : JumpDefect [(2, 2), (4, 4)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fff4aac3340d : JumpDefect [(1, 2), (5, 5)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ca3f13c4ccac : JumpDefect [(1, 6), (8, 8)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_493ede03002c : JumpDefect [(3, 3), (5, 5)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a8f3fd4d023 : JumpDefect [(1, 1), (3, 6)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_11a5c5ecd37f : JumpDefect [(1, 2), (4, 5)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5cd6718361c8 : JumpDefect [(1, 7), (9, 9)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cf8696747f70 : JumpDefect [(1, 7), (9, 10)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4c0b1a2c3109 : JumpDefect [(1, 1), (3, 10)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_03f84991956e : JumpDefect [(1, 1), (6, 6)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8c2a8a6aea15 : JumpDefect [(1, 4), (7, 8)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_cc7f4616b9eb : JumpDefect [(1, 3), (7, 7)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e522cc358a10 : JumpDefect [(1, 1), (3, 8)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85fa8e091b81 : JumpDefect [(1, 2), (6, 7)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_43b1558f1c4a : JumpDefect [(1, 12), (14, 20)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_442a34734bc3 : JumpDefect [(1, 2), (5, 7)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4595a1bbab04 : JumpDefect [(1, 9), (11, 18)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2e8a9e1d59e4 : JumpDefect [(1, 4), (7, 7)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bd80aebceab9 : JumpDefect [(1, 2), (11, 54)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a1f7be003afd : JumpDefect [(1, 9), (11, 13)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4f31ad8161ae : JumpDefect [(1, 2), (5, 8)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_707e36ba3c47 : JumpDefect [(1, 1), (4, 5)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3d9d2d7328ad : JumpDefect [(1, 6), (8, 12)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b99ac1ddfc60 : JumpDefect [(1, 10), (12, 15)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_db7b52315b88 : JumpDefect [(1, 7), (9, 13)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_facfdeaec741 : JumpDefect [(1, 10), (12, 12)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b8ccd74f7881 : JumpDefect [(1, 14), (16, 21)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_87a0b3a97000 : JumpDefect [(1, 5), (7, 10)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_96ea0e1bdfcb : JumpDefect [(1, 4), (6, 10)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fe1124b5ee0f : JumpDefect [(2, 2), (4, 4), (6, 6)]
    [(0, 2, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4aac140eb472 : JumpDefect [(4, 5), (7, 7)]
    [(1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0f2c9ab865fb : JumpDefect [(1, 2), (4, 10)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_37fb4ccf5bd5 : JumpDefect [(1, 3), (5, 19)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3d7585eafc8f : JumpDefect [(1, 6), (8, 11)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_dbdaf245c25c : JumpDefect [(1, 5), (8, 9), (12, 12), (14, 14), (20, 25), (27, 30)]
    [(4, 5, 8), (6, 9, 12), (7, 12, 14), (8, 14, 20), (14, 25, 27)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_736ac1b504ad : JumpDefect [(1, 8), (10, 11)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_924961dae9aa : JumpDefect [(1, 14), (16, 18)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_916e79305e58 : JumpDefect [(4, 4), (6, 7)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_803244e2de17 : JumpDefect [(1, 1), (5, 24)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_885927ae471e : JumpDefect [(1, 29), (31, 60)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1b6e115350e6 : JumpDefect [(1, 4), (7, 9)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a06cad9831ef : JumpDefect [(1, 1), (5, 86)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c968c112ba77 : JumpDefect [(1, 19), (21, 23)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_68756630a3a8 : JumpDefect [(1, 7), (13, 13)]
    [(6, 7, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_1c82ea162c56 : JumpDefect [(2, 2), (5, 6), (8, 8)]
    [(0, 2, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_ead5122c09e6 : JumpDefect [(1, 5), (7, 12)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a521ba310d9a : JumpDefect [(1, 297), (299, 315)]
    [(296, 297, 299)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_77b4d31085e9 : JumpDefect [(1, 34), (36, 46)]
    [(33, 34, 36)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_49e0f27bc295 : JumpDefect [(1, 1), (3, 64)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_97842680b346 : JumpDefect [(1, 27), (30, 49)]
    [(26, 27, 30)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_396bdb757994 : JumpDefect [(1, 9), (11, 15)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_7adc6bc9ecdc : JumpDefect [(10, 12), (15, 37)]
    [(2, 12, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_e606f7287891 : JumpDefect [(2, 6), (8, 14)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_a77496c2249d : JumpDefect [(1, 4), (6, 8)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6bd0f9f35db4 : JumpDefect [(1, 2), (4, 7)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3fc68423af40 : JumpDefect [(1, 2), (4, 12)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bc24ba6ee66e : JumpDefect [(1, 2), (8, 8)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fb952fcc7f95 : JumpDefect [(1, 4), (6, 9)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6408297abe04 : JumpDefect [(2, 4), (13, 14)]
    [(2, 4, 13)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_32ea55eb041c : JumpDefect [(1, 15), (17, 20)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_c4619e537496 : JumpDefect [(1, 12), (14, 17)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_0d9792e68906 : JumpDefect [(1, 20), (22, 29)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_49b223ca31b6 : JumpDefect [(1, 15), (17, 34)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_9df53212b257 : JumpDefect [(1, 16), (18, 18)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_96ca37cfd3d8 : JumpDefect [(1, 10), (12, 12), (15, 19)]
    [(9, 10, 12), (10, 12, 15)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_24ad5a5d2afb : JumpDefect [(1, 14), (16, 20)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_b0996ef4c056 : JumpDefect [(1, 3), (5, 23)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4578099e8f94 : JumpDefect [(1, 48), (50, 88)]
    [(47, 48, 50)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_8a7dbc77c594 : JumpDefect [(1, 33), (35, 36)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3e46751ba346 : JumpDefect [(1, 218), (220, 229), (231, 331)]
    [(217, 218, 220), (227, 229, 231)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_13f54f3bb9f4 : JumpDefect [(3, 3), (5, 8)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_2b40f3b8a34b : JumpDefect [(2, 11), (13, 15), (17, 40)]
    [(9, 11, 13), (12, 15, 17)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_d37bc7cc1ff4 : JumpDefect [(6, 6), (8, 16)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5164f9830a04 : JumpDefect [(1, 15), (28, 32)]
    [(14, 15, 28)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_72d936e53385 : JumpDefect [(2, 3), (22, 22)]
    [(1, 3, 22)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_aec7d92c48c0 : JumpDefect [(1, 2), (5, 11)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bbdfe5d44113 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_06479cd64d0b : JumpDefect [(1, 5), (7, 8)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_6e437732d58c : JumpDefect [(1, 3), (25, 25)]
    [(2, 3, 25)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_20775886daf9 : JumpDefect [(1, 3), (14, 14)]
    [(2, 3, 14)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_3ecef16cb498 : JumpDefect [(1, 5), (44, 44)]
    [(4, 5, 44)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_aab983040207 : JumpDefect [(1, 78), (80, 82)]
    [(77, 78, 80)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (758)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- normativa/legge/1996/665#art:14: repealed or reserved item (+ 6 read wrongly)
theorem par_repeat_2a00b282c150 : RepeatDefect [(2, 3), (3, 3)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/157#protocollo-art:vi: amending text (+ 52 read wrongly)
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/1253#art:1: suffix or variant (+ 1 more, 4 read wrongly)
theorem par_repeat_d1d9856a2d34 : RepeatDefect [(1, 3), (3, 4)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/120#art:4: suffix or variant
theorem par_repeat_145d6660621c : RepeatDefect [(1, 5), (5, 10)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1472#art:1: suffix or variant (+ 1 more)
theorem par_repeat_0a135f4fcf8a : RepeatDefect [(12, 12), (12, 12)]
    [(0, 12)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/424#art:1: suffix or variant
theorem par_repeat_39817495cae5 : RepeatDefect [(19, 19), (19, 19)]
    [(0, 19)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/428#art:1: suffix or variant; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_repeat_b412cfe2543e : RepeatDefect [(1, 9), (9, 9), (9, 10), (10, 10), (10, 10)]
    [(8, 9), (9, 9), (11, 10), (12, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/836#art:1: suffix or variant; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_repeat_f115d4c8f1f5 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 10)]
    [(8, 9), (9, 9), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/965#art:1: suffix or variant
theorem par_repeat_082ebb690813 : RepeatDefect [(1, 5), (5, 9), (9, 10), (10, 10), (10, 10)]
    [(4, 5), (9, 9), (11, 10), (12, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/992#art:1: amending text
theorem par_repeat_41e90113939d : RepeatDefect [(20, 20), (20, 20), (22, 34)]
    [(0, 20)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1983/1210#art:1: suffix or variant
theorem par_repeat_f0e76948265c : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11)]
    [(8, 9), (9, 9), (10, 9), (12, 10), (13, 10), (15, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1985/517#art:1: amending text
theorem par_repeat_381bde5a6aee : RepeatDefect [(9, 9), (9, 9)]
    [(0, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:54: amending text
theorem par_repeat_94b8320b5c78 : RepeatDefect [(1, 3), (80, 80), (86, 86), (86, 86)]
    [(4, 86)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1993/331#art:36: amending text
theorem par_jump_63dfdd21e518 : JumpDefect [(25, 25), (37, 38), (80, 80), (103, 104), (123, 124)]
    [(0, 25, 37), (2, 38, 80), (3, 80, 103), (5, 104, 123)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1995/322#art:6: repealed or reserved item (+ 4 read wrongly)
theorem par_jump_b28a009e4fbe : JumpDefect [(2, 2), (4, 7)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/156#art:11: repealed or reserved item (+ 3 more, 8 read wrongly)
theorem par_jump_3e8454915ed0 : JumpDefect [(1, 1), (5, 5)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:3: repealed or reserved item; list corrected: numbers printed inside a
--   line put back (+ 2 read wrongly)
theorem par_jump_9853ed0b8a4f : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1989/289#art:1: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_9cdf2925dfb6 : JumpDefect [(2, 6), (8, 12)]
    [(4, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/151#art:65: repealed or reserved item (+ 1 more)
theorem par_jump_cc1752014729 : JumpDefect [(3, 3), (7, 7)]
    [(0, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/257#art:4: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_dfc51db7fe7b : JumpDefect [(1, 2), (6, 6), (10, 10)]
    [(1, 2, 6), (2, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/53#art:6: amending text (+ 1 read wrongly)
theorem par_jump_1da29c67f0fe : JumpDefect [(1, 2), (10, 10)]
    [(1, 2, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:6: repealed or reserved item (+ 4 read wrongly)
theorem par_jump_69d9dbfab61e : JumpDefect [(1, 1), (9, 9)]
    [(0, 1, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/240#art:12: repealed or reserved item
theorem par_jump_77eab9299acd : JumpDefect [(13, 14), (36, 36)]
    [(1, 14, 36)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2012/229#art:10: repealed or reserved item (+ 7 read wrongly)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/70#art:80: repealed or reserved item
theorem par_jump_b7a579e19e59 : JumpDefect [(1, 2), (5, 5), (7, 7)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/159#art:1: repealed or reserved item; list corrected: cut where another list
--   begins
theorem par_jump_1fe5ca443d82 : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/37#art:2: repealed or reserved item
theorem par_jump_34d18203d28a : JumpDefect [(15, 15), (19, 19)]
    [(0, 15, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2022/203#art:66: repealed or reserved item (+ 1 more)
theorem par_jump_6b54e2ad0c88 : JumpDefect [(3, 3), (8, 8)]
    [(0, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2024/146#art:2: repealed or reserved item
theorem par_jump_ef03b7ec9887 : JumpDefect [(12, 12), (15, 15)]
    [(0, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2025/192#art:18: repealed or reserved item
theorem par_jump_dc178a763742 : JumpDefect [(1, 5), (11, 12)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:3: repealed or reserved item; list corrected: numbers printed inside a
--   line put back
theorem par_jump_62f9aac0112a : JumpDefect [(1, 8), (14, 14), (19, 20)]
    [(7, 8, 14), (8, 14, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:6: repealed or reserved item
theorem par_jump_653c1059dd8d : JumpDefect [(1, 2), (7, 8)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:6: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_8f9cd0839d10 : JumpDefect [(1, 1), (7, 8)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:6: repealed or reserved item
theorem par_jump_754ac4af5ebc : JumpDefect [(1, 1), (4, 5), (9, 9)]
    [(0, 1, 4), (2, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:6: repealed or reserved item
theorem par_jump_62ed5ec5bb2c : JumpDefect [(1, 2), (6, 6), (9, 9)]
    [(1, 2, 6), (2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1990/308#art:1: repealed or reserved item (+ 4 more)
theorem par_jump_6f6baad7455a : JumpDefect [(3, 9), (13, 13)]
    [(6, 9, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1993/217#art:4: repealed or reserved item
theorem par_jump_f674fb5f3a6c : JumpDefect [(10, 10), (20, 21)]
    [(0, 10, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1995/322#art:1: repealed or reserved item
theorem par_jump_8b0d4e281aad : JumpDefect [(2, 3), (7, 7)]
    [(1, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1997/390#art:5: repealed or reserved item
theorem par_jump_5d0cf99077cf : JumpDefect [(6, 7), (13, 13)]
    [(1, 7, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1998/325#art:3: repealed or reserved item
theorem par_jump_bfe250fd65e2 : JumpDefect [(2, 7), (12, 12)]
    [(5, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2002/165#art:2: amending text
theorem par_jump_644dc3d4f345 : JumpDefect [(2, 4), (21, 26), (35, 35), (41, 41), (43, 43), (50, 51), (53, 53), (55, 56), (59, 59), (66, 66), (68, 69), (72, 72), (86, 86), (102, 102), (107, 109), (113, 114), (151, 151), (154, 154), (157, 157)]
    [(2, 4, 21), (8, 26, 35), (9, 35, 41), (10, 41, 43), (11, 43, 50), (13, 51, 53), (14, 53, 55), (16, 56, 59), (17, 59, 66), (18, 66, 68), (20, 69, 72), (21, 72, 86), (22, 86, 102), (23, 102, 107), (26, 109, 113), (28, 114, 151), (29, 151, 154), (30, 154, 157)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2014/191#art:6: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_346bdc447cfb : JumpDefect [(1, 3), (9, 9)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2014/161#art:14: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_b9c058057bbf : JumpDefect [(1, 6), (13, 13)]
    [(5, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2011/226#art:1: repealed or reserved item
theorem par_jump_73cc7197a19a : JumpDefect [(1, 4), (13, 13)]
    [(3, 4, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2011/226#art:1: repealed or reserved item
theorem par_jump_ea29666fddf5 : JumpDefect [(1, 1), (21, 21)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2012/76#art:8: repealed or reserved item
theorem par_jump_d2207b174b9b : JumpDefect [(2, 3), (6, 7)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/143#art:1: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_f1af194dc4d8 : JumpDefect [(1, 1), (8, 8)]
    [(0, 1, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/47#art:1: repealed or reserved item
theorem par_jump_4ccdeea80bd6 : JumpDefect [(13, 13), (19, 19)]
    [(0, 13, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1948/1550#art:1: budget headings
theorem par_jump_f25c3069f168 : JumpDefect [(72, 72), (277, 277)]
    [(0, 72, 277)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/1805#art:1: amending text
theorem par_jump_e7888128edc8 : JumpDefect [(6, 10), (12, 14)]
    [(4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/1824#art:1: amending text (+ 1 read wrongly)
theorem par_jump_157bd5fe476c : JumpDefect [(1, 3), (8, 10)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/1824#art:1: amending text
theorem par_jump_c666e77bf02e : JumpDefect [(1, 3), (9, 12)]
    [(2, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/472#art:1: amending text
theorem par_jump_1335454e0be1 : JumpDefect [(8, 9), (11, 11)]
    [(1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/788#art:1: amending text; list corrected: cut where another list begins (+ 1 read wrongly)
theorem par_jump_9557722e8d34 : JumpDefect [(7, 7), (25, 25)]
    [(0, 7, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1171#art:1: amending text
theorem par_jump_484a524063c5 : JumpDefect [(6, 10), (16, 19), (24, 24)]
    [(4, 10, 16), (8, 19, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1212#art:1: amending text (+ 1 more)
theorem par_jump_25e6cc8a4fb6 : JumpDefect [(1, 7), (25, 25)]
    [(6, 7, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/684#art:1: amending text
theorem par_jump_cb4b006c353c : JumpDefect [(5, 5), (8, 8), (11, 11)]
    [(0, 5, 8), (1, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/276#art:1: amending text
theorem par_jump_cb1f51af5a5f : JumpDefect [(1, 1), (3, 3), (6, 6)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/424#art:1: amending text (+ 1 more)
theorem par_jump_e4338de29085 : JumpDefect [(7, 7), (14, 14)]
    [(0, 7, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/648#art:1: amending text
theorem par_jump_2338c0eebe53 : JumpDefect [(1, 1), (6, 6), (26, 26)]
    [(0, 1, 6), (1, 6, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/762#art:1: amending text
theorem par_jump_36eb9aba5590 : JumpDefect [(1, 1), (3, 3), (8, 10)]
    [(0, 1, 3), (1, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1974/79#art:1: amending text
theorem par_jump_f77d82794791 : JumpDefect [(5, 7), (9, 9), (32, 32)]
    [(2, 7, 9), (3, 9, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1976/416#scambi:di/note: suffix or variant
theorem par_jump_354007da07b6 : JumpDefect [(1, 1), (3, 13)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1978/714#art:8: amending text
theorem par_jump_948e5be99acc : JumpDefect [(3, 3), (9, 9)]
    [(0, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/588#art:1: amending text
theorem par_jump_a2154932b51d : JumpDefect [(3, 3), (10, 10)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/94#art:9: amending text
theorem par_jump_21d533574801 : JumpDefect [(7, 7), (9, 10)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1981/1116#art:1: amending text; list corrected: cut where another list begins
theorem par_jump_58032571dcf1 : JumpDefect [(124, 124), (138, 138)]
    [(0, 124, 138)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/384#art:1: amending text
theorem par_jump_172caf5e3605 : JumpDefect [(2, 2), (6, 6)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/828#art:1: amending text
theorem par_jump_e36e3b2b0a80 : JumpDefect [(7, 7), (9, 9), (11, 11)]
    [(0, 7, 9), (1, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1994/339#art:1: repealed or reserved item (+ 10 more)
theorem par_jump_05333cda2ce7 : JumpDefect [(2, 2), (7, 9)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1997/514#art:1: repealed or reserved item
theorem par_jump_a770c29dad1f : JumpDefect [(2, 11), (44, 44)]
    [(9, 11, 44)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1999/254#art:33: repealed or reserved item
theorem par_jump_3a80c888b005 : JumpDefect [(8, 9), (12, 12)]
    [(1, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/286#art:1: repealed or reserved item
theorem par_jump_d1aa496d2198 : JumpDefect [(2, 11), (39, 39)]
    [(9, 11, 39)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/48#art:1: repealed or reserved item
theorem par_jump_ceb045ae5388 : JumpDefect [(2, 11), (79, 79), (83, 84)]
    [(9, 11, 79), (10, 79, 83)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2001/416#art:1: repealed or reserved item
theorem par_jump_0ab08b8f74f5 : JumpDefect [(31, 31), (33, 33)]
    [(0, 31, 33)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2013/49#art:9: repealed or reserved item
theorem par_jump_4203858410bc : JumpDefect [(7, 8), (10, 10)]
    [(1, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2018/40#art:17: repealed or reserved item
theorem par_jump_652cb348dc37 : JumpDefect [(7, 7), (9, 9)]
    [(0, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1988/67#art:10: repealed or reserved item; list corrected: numbers printed inside a line put back
theorem par_jump_468e207a8040 : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1991/9#art:18: repealed or reserved item
theorem par_jump_b0c30ab786f9 : JumpDefect [(4, 4), (14, 14)]
    [(0, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/47#art:1: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_c0df93688591 : JumpDefect [(2, 5), (7, 7)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/189#art:1: repealed or reserved item
theorem par_jump_1cf7c47016a2 : JumpDefect [(4, 4), (11, 11)]
    [(0, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo:2: amending text
theorem par_jump_ecdab328438f : JumpDefect [(17, 19), (82, 85)]
    [(2, 19, 82)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1998/122#art:1: repealed or reserved item
theorem par_jump_09a9e782b6b4 : JumpDefect [(2, 2), (11, 11)]
    [(0, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2001/122#art:15: repealed or reserved item (+ 1 read wrongly)
theorem par_jump_ae09b5782222 : JumpDefect [(2, 2), (7, 7)]
    [(0, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2003/3#art:7: repealed or reserved item
theorem par_jump_c4de7ea09eda : JumpDefect [(2, 5), (9, 9), (19, 19)]
    [(3, 5, 9), (4, 9, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:4: amending text
theorem par_jump_0654c288c42a : JumpDefect [(9, 9), (17, 18)]
    [(0, 9, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:6: amending text
theorem par_jump_55d88bff08ae : JumpDefect [(3, 3), (13, 13)]
    [(0, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1988/397#art:9~2: suffix or variant
theorem art_repeat_39bcff445f36 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 10)]
    [(8, 9), (9, 9), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1994/564#art:2~2: suffix or variant
theorem art_repeat_681ddf59adbe : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 6)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2000/82#art:2~2: suffix or variant
theorem art_repeat_faf2bc3c9063 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 5)]
    [(1, 2), (2, 2), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2002/236#art:13~2: suffix or variant
theorem art_repeat_a59683344fa3 : RepeatDefect [(1, 13), (13, 13), (13, 14)]
    [(12, 13), (13, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2003/355#art:23~2: suffix or variant
theorem art_repeat_416a09cd07e3 : RepeatDefect [(1, 23), (23, 23), (23, 24)]
    [(22, 23), (23, 23)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/115#art:14~2: suffix or variant
theorem art_repeat_54cdb04363ef : RepeatDefect [(1, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 14), (14, 15)]
    [(13, 14), (14, 14), (15, 14), (16, 14), (17, 14), (18, 14), (19, 14), (20, 14), (21, 14), (22, 14), (23, 14), (24, 14), (25, 14), (26, 14), (27, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/203#art:11~2: suffix or variant
theorem art_repeat_7c64d849e088 : RepeatDefect [(1, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 13)]
    [(10, 11), (11, 11), (12, 11), (13, 11), (14, 11), (15, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/250#art:1~2: suffix or variant (+ 8 more)
theorem art_repeat_f679aa3f6565 : RepeatDefect [(1, 1), (1, 6)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/272#art:4~2: suffix or variant
theorem art_repeat_4f5d011a3a63 : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 6)]
    [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4), (10, 4), (11, 4), (12, 4), (13, 4), (14, 4), (15, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/273#art:39~2: suffix or variant
theorem art_repeat_4fd8a45c0a6f : RepeatDefect [(1, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 39), (39, 40)]
    [(38, 39), (39, 39), (40, 39), (41, 39), (42, 39), (43, 39), (44, 39), (45, 39), (46, 39), (47, 39), (48, 39), (49, 39), (50, 39), (51, 39), (52, 39), (53, 39), (54, 39), (55, 39), (56, 39), (57, 39)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/7#art:7~2: suffix or variant
theorem art_repeat_41de6df17c05 : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 9)]
    [(6, 7), (7, 7), (8, 7), (9, 7), (10, 7), (11, 7), (12, 7), (13, 7), (14, 7), (15, 7), (16, 7), (17, 7), (18, 7), (19, 7), (20, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2008/171#art:4~2: suffix or variant
theorem art_repeat_ad00d041adee : RepeatDefect [(1, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5)]
    [(3, 4), (4, 4), (5, 4), (6, 4), (7, 4), (8, 4), (9, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2008/59#art:8~2: suffix or variant
theorem art_repeat_db1078bc8757 : RepeatDefect [(1, 8), (8, 8), (8, 12)]
    [(7, 8), (8, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2012/179#art:16~2: suffix or variant
theorem art_repeat_737d265fed26 : RepeatDefect [(1, 16), (16, 34), (34, 34), (34, 39)]
    [(15, 16), (34, 34), (35, 34)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2012/83#art:17~2: suffix or variant
theorem art_repeat_0b1edd651c57 : RepeatDefect [(1, 17), (17, 17), (17, 17), (17, 70)]
    [(16, 17), (17, 17), (18, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2012/95#art:23~2: suffix or variant
theorem art_repeat_e8aa42877519 : RepeatDefect [(1, 23), (23, 23), (23, 25)]
    [(22, 23), (23, 23)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2014/132#art:11~2: suffix or variant
theorem art_repeat_5fa83c6da57e : RepeatDefect [(1, 11), (11, 23)]
    [(10, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2015/78#art:9~2: suffix or variant
theorem art_repeat_9ec93d8e68bc : RepeatDefect [(1, 9), (9, 9), (9, 18)]
    [(8, 9), (9, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2017/148#art:19~2: suffix or variant
theorem art_repeat_db18e7379a9b : RepeatDefect [(1, 19), (19, 19), (19, 19), (19, 19), (19, 19), (19, 21)]
    [(18, 19), (19, 19), (20, 19), (21, 19), (22, 19)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2017/8#art:18~2: suffix or variant
theorem art_repeat_92cf7b86da2c : RepeatDefect [(1, 18), (18, 22)]
    [(17, 18)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2018/119#art:25~2: suffix or variant
theorem art_repeat_679fb40a536e : RepeatDefect [(1, 25), (25, 27)]
    [(24, 25)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2019/123#art:9~2: suffix or variant
theorem art_repeat_5b104faa6810 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 10)]
    [(8, 9), (9, 9), (10, 9), (11, 9), (12, 9), (13, 9), (14, 9), (15, 9), (16, 9), (17, 9), (18, 9), (19, 9), (20, 9), (21, 9), (22, 9), (23, 9), (24, 9), (25, 9), (26, 9), (27, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2020/137#art:13~2: suffix or variant
theorem art_repeat_f1abafb57f16 : RepeatDefect [(1, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 19), (19, 19), (19, 31), (31, 31), (31, 31), (31, 35)]
    [(12, 13), (13, 13), (14, 13), (15, 13), (16, 13), (17, 13), (18, 13), (19, 13), (26, 19), (27, 19), (40, 31), (41, 31), (42, 31)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2021/52#art:11~2: suffix or variant
theorem art_repeat_9bd5e15930e7 : RepeatDefect [(1, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 14)]
    [(10, 11), (11, 11), (12, 11), (13, 11), (14, 11), (15, 11), (16, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2021/80#art:17~2: suffix or variant
theorem art_repeat_05d43f383516 : RepeatDefect [(1, 17), (17, 17), (17, 17), (17, 19)]
    [(16, 17), (17, 17), (18, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2022/162#art:5~2: suffix or variant
theorem art_repeat_91415f1bf907 : RepeatDefect [(1, 5), (5, 5), (5, 5), (5, 5), (5, 9)]
    [(4, 5), (5, 5), (6, 5), (7, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2023/3#art:3~2: suffix or variant
theorem art_repeat_05bab47d4200 : RepeatDefect [(1, 3), (3, 3), (3, 3), (3, 6)]
    [(2, 3), (3, 3), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2023/61#art:20~2: suffix or variant
theorem art_repeat_e883bd6e4afa : RepeatDefect [(1, 20), (20, 20), (20, 23)]
    [(19, 20), (20, 20)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2024/76#art:9~2: suffix or variant
theorem art_repeat_dc9618b576a5 : RepeatDefect [(1, 9), (9, 9), (9, 9), (9, 12)]
    [(8, 9), (9, 9), (10, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2026/63#art:1~2: suffix or variant
theorem art_repeat_c29953f4a341 : RepeatDefect [(1, 1), (1, 1), (1, 2)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/1027#art:1~2: annex (+ 12 more)
theorem art_repeat_771c1862a2d7 : RepeatDefect [(1, 1), (1, 2), (2, 18)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/1040#art:1~2: annex (+ 10 more)
theorem art_repeat_4362431302e5 : RepeatDefect [(1, 1), (1, 15)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/1080#art:1~2: annex (+ 4 more)
theorem art_repeat_074b75db8e11 : RepeatDefect [(1, 1), (1, 2), (2, 2)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/1132#art:1~2: annex (+ 7 more)
theorem art_repeat_ca592f89bc4f : RepeatDefect [(1, 1), (1, 2), (2, 16)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/1133#art:1~2: annex (+ 11 more)
theorem art_repeat_0cea73b98499 : RepeatDefect [(1, 1), (1, 2), (2, 14)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/385#art:1~2: annex
theorem art_repeat_2ca686272887 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 44)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (15, 5), (16, 5), (18, 6), (19, 6), (21, 7), (22, 7), (24, 8), (25, 8), (27, 9), (29, 10), (31, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/470#art:1~2: annex (+ 13 more)
theorem art_repeat_05431fc3ef58 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/525#art:1~2: annex (+ 10 more)
theorem art_repeat_7e60544d2882 : RepeatDefect [(1, 1), (1, 2), (2, 17)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/616#art:1~2: annex
theorem art_repeat_7d494187e69a : RepeatDefect [(1, 1), (1, 2), (2, 96)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/840#art:1~2: annex
theorem art_repeat_c4ed10f6f66f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/885#art:1~2: annex
theorem art_repeat_9a6be9ea53f8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/909#art:1~2: annex (+ 16 more)
theorem art_repeat_cb652c65fb2d : RepeatDefect [(1, 1), (1, 2), (2, 9)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/917#art:1~2: annex (+ 8 more)
theorem art_repeat_15c80fd7698d : RepeatDefect [(1, 1), (1, 2), (2, 7)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/947#art:1~2: annex (+ 17 more)
theorem art_repeat_56740930dd19 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 7)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/971#art:1~2: annex (+ 9 more)
theorem art_repeat_11ded6a88694 : RepeatDefect [(1, 1), (1, 2), (2, 15)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/231#art:25~2: suffix or variant
theorem art_repeat_9e22d6766e6c : RepeatDefect [(1, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 25), (25, 85)]
    [(24, 25), (25, 25), (26, 25), (27, 25), (28, 25), (29, 25), (30, 25), (31, 25), (32, 25), (33, 25)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2002/190#art:20~2: suffix or variant
theorem art_repeat_8d72eab2061b : RepeatDefect [(1, 20), (20, 20)]
    [(19, 20)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2003/196#art:2~2: suffix or variant (+ 1 more)
theorem art_repeat_9ef6518e0f80 : RepeatDefect [(1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 186)]
    [(1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2003/259#art:98~2: suffix or variant
theorem art_repeat_d3706daf19d2 : RepeatDefect [(1, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 98), (98, 221)]
    [(97, 98), (98, 98), (99, 98), (100, 98), (101, 98), (102, 98), (103, 98), (104, 98), (105, 98), (106, 98), (107, 98), (108, 98), (109, 98), (110, 98), (111, 98), (112, 98), (113, 98), (114, 98), (115, 98)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2005/171#art:49~2: suffix or variant
theorem art_repeat_60ac67f58882 : RepeatDefect [(1, 49), (49, 49), (49, 67)]
    [(48, 49), (49, 49)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2005/189#art:1~2: annex (+ 1 more)
theorem art_repeat_4d66eecd9adc : RepeatDefect [(1, 1), (1, 2), (2, 38)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2005/30#art:136~2: suffix or variant
theorem art_repeat_344a3818d7e0 : RepeatDefect [(1, 136), (136, 136), (136, 136), (136, 246)]
    [(135, 136), (136, 136), (137, 136)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/160#art:46~2: suffix or variant
theorem art_repeat_2000a26b9147 : RepeatDefect [(1, 46), (46, 46), (46, 46), (46, 56)]
    [(45, 46), (46, 46), (47, 46)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2007/231#art:1~2: annex
theorem art_repeat_3111ca7f1871 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 74)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/28#art:15~2: suffix or variant
theorem art_repeat_5e14429b8d1d : RepeatDefect [(1, 15), (15, 24)]
    [(14, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/66#art:2212~2: suffix or variant
theorem art_repeat_4d12cd394b63 : RepeatDefect [(1, 2212), (2212, 2212), (2212, 2212), (2212, 2212), (2212, 2212), (2212, 2212), (2212, 2212), (2212, 2233), (2233, 2233), (2233, 2233), (2233, 2247), (2247, 2247), (2247, 2272)]
    [(2211, 2212), (2212, 2212), (2213, 2212), (2214, 2212), (2215, 2212), (2216, 2212), (2217, 2212), (2239, 2233), (2240, 2233), (2241, 2233), (2256, 2247), (2257, 2247)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2011/93#art:33~2: suffix or variant
theorem art_repeat_be06c9c19233 : RepeatDefect [(1, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 33), (33, 50)]
    [(32, 33), (33, 33), (34, 33), (35, 33), (36, 33), (37, 33), (38, 33), (39, 33), (40, 33), (41, 33), (42, 33), (43, 33), (44, 33), (45, 33), (46, 33), (47, 33), (48, 33), (49, 33), (50, 33), (51, 33), (52, 33), (53, 33), (54, 33), (55, 33), (56, 33)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/180#art:16~2: suffix or variant
theorem art_repeat_95818f34c9f8 : RepeatDefect [(1, 16), (16, 16), (16, 16), (16, 16), (16, 107)]
    [(15, 16), (16, 16), (17, 16), (18, 16)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/97#art:13~2: suffix or variant
theorem art_repeat_f88052b2c831 : RepeatDefect [(1, 13), (13, 13), (13, 18)]
    [(12, 13), (13, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2020/101#art:9~2: annex
theorem art_repeat_68e5d226b99e : RepeatDefect [(1, 9), (9, 10), (10, 245)]
    [(8, 9), (10, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2020/47#art:42~2: suffix or variant
theorem art_repeat_51e8d7fe68f0 : RepeatDefect [(1, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 42), (42, 47)]
    [(41, 42), (42, 42), (43, 42), (44, 42), (45, 42), (46, 42), (47, 42), (48, 42), (49, 42), (50, 42)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2023/42#art:24~2: suffix or variant
theorem art_repeat_7c2a2cffd2f5 : RepeatDefect [(1, 24), (24, 26)]
    [(23, 24)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2024/173#art:1~2: annex, suffix or variant
theorem art_repeat_2d302ac093d3 : RepeatDefect [(1, 1), (1, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 69), (69, 102)]
    [(0, 1), (69, 69), (70, 69), (71, 69), (72, 69), (73, 69), (74, 69), (75, 69), (76, 69), (77, 69), (78, 69), (79, 69), (80, 69), (81, 69), (82, 69), (83, 69), (84, 69), (85, 69), (86, 69), (87, 69), (88, 69), (89, 69), (90, 69), (91, 69)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2024/174#art:1~2: annex (+ 3 more)
theorem art_repeat_94eb98115cab : RepeatDefect [(1, 1), (1, 100)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2024/175#art:1~2: annex
theorem art_repeat_e395c232cfac : RepeatDefect [(1, 1), (1, 131)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2025/123#art:1~2: annex
theorem art_repeat_6d329d14dc8c : RepeatDefect [(1, 1), (1, 205)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2025/33#art:1~2: annex
theorem art_repeat_76073196e565 : RepeatDefect [(1, 1), (1, 243)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/10#art:1~2: annex (+ 1 more)
theorem art_repeat_8ab2dcf0fd50 : RepeatDefect [(1, 1), (1, 171)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1988/132#art:1~2: annex (+ 11 more)
theorem art_repeat_ae83a2aafffa : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 21)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1988/214#art:1~2: annex
theorem art_repeat_8a02f2ba0a44 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1988/534#art:1~2: annex (+ 5 more)
theorem art_repeat_4c15c0ea291a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 28)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1990/392#art:1~2: annex
theorem art_repeat_e321d3845595 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 15)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (11, 4), (13, 5), (14, 5), (16, 6), (17, 6), (19, 7), (20, 7), (22, 8), (23, 8), (25, 9), (27, 10), (29, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1992/238#art:1~2: annex (+ 7 more)
theorem art_repeat_1f4368aebe9a : RepeatDefect [(1, 1), (1, 8)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1992/430#art:1~2: annex (+ 4 more)
theorem art_repeat_14ae304da55e : RepeatDefect [(1, 1), (1, 28)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1992/582#art:1~2: annex (+ 2 more)
theorem art_repeat_cf4a4c6a6edd : RepeatDefect [(1, 1), (1, 35)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1992/583#art:1~2: annex (+ 14 more)
theorem art_repeat_f1ea56d53858 : RepeatDefect [(1, 1), (1, 7)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1994/585#art:1~2: annex
theorem art_repeat_2869950650c9 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 15)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (17, 6), (18, 6), (20, 7), (21, 7), (23, 8), (24, 8), (26, 9), (28, 10), (30, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2003/399#art:1~2: annex (+ 8 more)
theorem art_repeat_e8b12ae79192 : RepeatDefect [(1, 1), (1, 17)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2005/302#art:1~2: annex (+ 1 more)
theorem art_repeat_02b0474531e9 : RepeatDefect [(1, 1), (1, 22)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2008/146#art:91~2: suffix or variant
theorem art_repeat_bb1241129b71 : RepeatDefect [(1, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 91), (91, 94)]
    [(90, 91), (91, 91), (92, 91), (93, 91), (94, 91), (95, 91)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2009/63#art:1~2: annex (+ 1 more)
theorem art_repeat_fe8a6ad978c2 : RepeatDefect [(1, 1), (1, 34)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2010/33#art:63~2: suffix or variant
theorem art_repeat_346c8e73fbcf : RepeatDefect [(1, 63), (63, 63), (63, 63), (63, 68)]
    [(62, 63), (63, 63), (64, 63)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2011/188#art:1~2: annex (+ 18 more)
theorem art_repeat_b48edfecbaee : RepeatDefect [(1, 1), (1, 9)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2012/142#art:1~2: annex (+ 6 more)
theorem art_repeat_e38a46867675 : RepeatDefect [(1, 1), (1, 5)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2012/143#art:1~2: annex (+ 13 more)
theorem art_repeat_2823e0e7a78d : RepeatDefect [(1, 1), (1, 19)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2012/202#art:1~2: annex (+ 4 more)
theorem art_repeat_86f06165adb3 : RepeatDefect [(1, 1), (1, 53)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/107#art:1~2: annex (+ 5 more)
theorem art_repeat_42f831d20081 : RepeatDefect [(1, 1), (1, 39)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2014/137#art:1~2: annex (+ 8 more)
theorem art_repeat_0f331c0be674 : RepeatDefect [(1, 1), (1, 3)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2015/230#art:1~2: annex
theorem art_repeat_100ebe2e2d01 : RepeatDefect [(1, 1), (1, 2), (2, 67)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2017/39#art:1~2: annex (+ 14 more)
theorem art_repeat_7deb5f8b9410 : RepeatDefect [(1, 1), (1, 18)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2022/154#art:1~2: annex (+ 21 more)
theorem art_repeat_199e62237c4f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 30)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dlgslgt/1945/223#art:1~2: annex
theorem art_repeat_2a8a7b769461 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 9), (9, 10), (10, 25)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (7, 2), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (19, 3), (21, 4), (22, 4), (23, 4), (24, 4), (25, 4), (26, 4), (28, 5), (29, 5), (30, 5), (31, 5), (32, 5), (34, 6), (35, 6), (36, 6), (37, 6), (39, 7), (40, 7), (41, 7), (43, 8), (44, 8), (45, 8), (47, 9), (49, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dlgslgt/1945/278#art:1~2: annex (+ 6 more)
theorem art_repeat_2cc4c0952001 : RepeatDefect [(1, 1), (1, 23)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dlgslgt/1945/393#art:1~2: annex (+ 15 more)
theorem art_repeat_4a7ebf3c973e : RepeatDefect [(1, 1), (1, 2), (2, 3)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dlgslgt/1945/515#art:1~2: annex (+ 7 more)
theorem art_repeat_454521adb999 : RepeatDefect [(1, 1), (1, 2), (2, 10)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dlgslgt/1945/76#art:1~2: annex (+ 1 more)
theorem art_repeat_02fc5419c805 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dlgslgt/1945/88#art:1~2: annex
theorem art_repeat_adec09d87686 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 17)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dm/1991/232#art:1~2: annex
theorem art_repeat_8bc630de559d : RepeatDefect [(1, 1), (1, 123)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpcm/1987/475#art:1~2: annex (+ 1 more)
theorem art_repeat_b1b1a6bf015f : RepeatDefect [(1, 1), (1, 2), (2, 48)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpcm/1994/565#art:1~2: annex
theorem art_repeat_bf60c0ebcbb0 : RepeatDefect [(1, 1), (1, 2), (2, 66)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpcm/1997/110#art:1~2: annex (+ 2 more)
theorem art_repeat_da1341662bf3 : RepeatDefect [(1, 1), (1, 42)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpcm/2005/97#art:1~2: annex (+ 3 more)
theorem art_repeat_9b411aadd5d0 : RepeatDefect [(1, 1), (1, 51)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpcm/2016/40#art:1~2: annex
theorem art_repeat_9eaf5f819a1e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1948/1458#art:1~2: annex (+ 17 more)
theorem art_repeat_3faec0fab5b3 : RepeatDefect [(1, 1), (1, 16)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1948/1630#art:1~2: annex (+ 13 more)
theorem art_repeat_7fd0eff68cdb : RepeatDefect [(1, 1), (1, 2), (2, 6)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1948/1659#art:1~2: annex (+ 3 more)
theorem art_repeat_e6ab0b61e950 : RepeatDefect [(1, 1), (1, 2), (2, 25)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1948/1677#art:1~2: annex
theorem art_repeat_0878f7c94987 : RepeatDefect [(1, 1), (1, 2), (2, 14), (16, 26)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1948/603#art:1~2: annex
theorem art_repeat_1345041b73f8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 98)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12), (25, 13), (27, 14), (29, 15), (31, 16), (33, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1949/1142#art:1~2: annex
theorem art_repeat_23081a55c7ba : RepeatDefect [(1, 1), (1, 2), (2, 90)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1949/492#art:1~2: annex (+ 7 more)
theorem art_repeat_09c9cb6cc227 : RepeatDefect [(1, 1), (1, 20)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1950/442#art:1~2: annex (+ 1 more)
theorem art_repeat_366b528171a0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 42)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1950/866#art:1~2: annex (+ 4 more)
theorem art_repeat_d15a37f67b2b : RepeatDefect [(1, 1), (1, 43)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/1731#art:1~2: annex (+ 7 more)
theorem art_repeat_24b3b777851e : RepeatDefect [(1, 1), (1, 2), (2, 11)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/176#art:1~2: annex
theorem art_repeat_0de5ee844da2 : RepeatDefect [(1, 1), (1, 2), (2, 47), (49, 62)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/224#art:1~2: annex (+ 4 more)
theorem art_repeat_a281cebede69 : RepeatDefect [(1, 1), (1, 2), (2, 28)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/638#art:1~2: annex (+ 7 more)
theorem art_repeat_d845fa6756cf : RepeatDefect [(1, 1), (1, 2), (2, 8)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1952/1060#art:1~2: annex
theorem art_repeat_253e6d5fb12b : RepeatDefect [(1, 1), (1, 2), (2, 53)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1952/656#art:1~2: annex
theorem art_repeat_c7cd0df22460 : RepeatDefect [(1, 1), (1, 125)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1953/1228#art:1~2: annex (+ 1 more)
theorem art_repeat_dbd94ff2cbca : RepeatDefect [(1, 1), (1, 33)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1953/410#art:1~2: annex (+ 7 more)
theorem art_repeat_8e40b307140c : RepeatDefect [(1, 1), (1, 2), (2, 13)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1953/412#art:1~2: annex (+ 4 more)
theorem art_repeat_1e31b20e79fe : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 38)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/1105#art:1~2: annex (+ 25 more)
theorem art_repeat_2622dc2d8506 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 9)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/263#art:1~2: annex (+ 27 more)
theorem art_repeat_46a63e811522 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 8)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/35#art:1~2: annex (+ 18 more)
theorem art_repeat_4c75301acea5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 8)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/371#art:1~2: annex
theorem art_repeat_974a533cba25 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/580#art:1~2: annex
theorem art_repeat_bc08618f9643 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 7)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (14, 5), (16, 6), (18, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/976#art:1~2: annex (+ 19 more)
theorem art_repeat_f53a041ca9ae : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/1312#art:1~2: annex
theorem art_repeat_028dcada1145 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 11)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/1388#art:1~2: annex
theorem art_repeat_d7ceb1e16386 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 8)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/1648#art:1~2: annex (+ 7 more)
theorem art_repeat_6a4f86459be2 : RepeatDefect [(1, 1), (1, 31)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/756#art:2~2: annex
theorem art_repeat_32a9a054cf85 : RepeatDefect [(1, 2), (2, 3), (3, 9)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/893#art:1~2: annex (+ 6 more)
theorem art_repeat_cdb177a67516 : RepeatDefect [(1, 1), (1, 2), (2, 23)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1136#art:1~2: annex (+ 4 more)
theorem art_repeat_07b0062ab39d : RepeatDefect [(1, 1), (1, 1)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1145#art:1~2: annex (+ 12 more)
theorem art_repeat_4225da4b7f40 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 10)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1200#art:1~2: annex (+ 1 more)
theorem art_repeat_52c5bbf90521 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1235#art:1~2: annex (+ 18 more)
theorem art_repeat_06133cd8ab5a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 7)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1333#art:1~2: annex (+ 9 more)
theorem art_repeat_68b2053ec006 : RepeatDefect [(1, 1), (1, 13)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1405#art:1~2: annex (+ 4 more)
theorem art_repeat_d7b853b2986f : RepeatDefect [(1, 1), (1, 68)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1411#art:1~2: annex (+ 26 more)
theorem art_repeat_dd097723152c : RepeatDefect [(1, 1), (1, 2), (2, 4)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1420#art:1~2: annex (+ 14 more)
theorem art_repeat_53bbff4fe5b3 : RepeatDefect [(1, 1), (1, 14)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/319#art:1~2: annex (+ 6 more)
theorem art_repeat_4478f75657f5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 3)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/918#art:1~2: annex (+ 17 more)
theorem art_repeat_873b5a2df1fc : RepeatDefect [(1, 1), (1, 11)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/985#art:1~2: annex (+ 1 more)
theorem art_repeat_95dbc37963b5 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 8)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1958/11#art:1~2: annex (+ 8 more)
theorem art_repeat_335e448ba976 : RepeatDefect [(1, 1), (1, 2)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1958/1103#art:1~2: annex (+ 1 more)
theorem art_repeat_7995aa1c4183 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 9)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1958/1105#art:1~2: annex (+ 1 more)
theorem art_repeat_0a5cac7d7277 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 52)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1958/520#art:1~2: annex
theorem art_repeat_ef7cbf0a1e04 : RepeatDefect [(1, 1), (1, 59)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1958/719#art:1~2: annex (+ 2 more)
theorem art_repeat_02226736774c : RepeatDefect [(1, 1), (1, 40)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1958/956#art:1~2: annex
theorem art_repeat_6c82e7158770 : RepeatDefect [(1, 1), (1, 2), (2, 146)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/1213#art:1~2: annex (+ 6 more)
theorem art_repeat_eb3d7d6cbe29 : RepeatDefect [(1, 1), (1, 2), (2, 21)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/1229#art:1~2: annex
theorem art_repeat_2471725546ba : RepeatDefect [(1, 1), (1, 2), (2, 186)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/1429#art:1~2: annex
theorem art_repeat_42094fcf91df : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 46), (48, 54)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/2#art:1~2: annex (+ 3 more)
theorem art_repeat_b54d6a714439 : RepeatDefect [(1, 1), (1, 29)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/911#art:1~2: annex
theorem art_repeat_1d9ff37a1fc4 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 18)]
    [(0, 1), (1, 1), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/964#art:1~2: annex (+ 24 more)
theorem art_repeat_2f1d2a20aa18 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 9)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1082#art:1~2: annex (+ 5 more)
theorem art_repeat_8797a310c41a : RepeatDefect [(1, 1), (1, 4)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1108#art:1~2: annex (+ 1 more)
theorem art_repeat_06a4f2cd024d : RepeatDefect [(1, 1), (1, 44)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1271#art:1~2: annex
theorem art_repeat_93312376db1a : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 51)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12), (25, 13), (27, 14), (29, 15), (31, 16), (33, 17), (35, 18), (37, 19), (39, 20), (41, 21), (43, 22), (45, 23), (47, 24), (49, 25), (51, 26), (53, 27), (55, 28), (57, 29), (59, 30), (61, 31), (63, 32), (65, 33), (67, 34), (69, 35), (71, 36), (73, 37), (75, 38), (77, 39), (79, 40)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1325#art:1~2: annex
theorem art_repeat_238c101623c3 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 12)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1417#art:1~2: annex
theorem art_repeat_840d084bc2fa : RepeatDefect [(1, 1), (1, 54)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1418#art:1~2: annex
theorem art_repeat_78134694624f : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 42)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (11, 4), (13, 5), (14, 5), (16, 6), (18, 7), (20, 8), (22, 9), (24, 10), (26, 11), (28, 12), (30, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1432#art:1~2: annex (+ 1 more)
theorem art_repeat_82f2ea3eb02d : RepeatDefect [(1, 1), (1, 47)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1627#art:1~2: annex (+ 2 more)
theorem art_repeat_2d671c8a0c8f : RepeatDefect [(1, 1), (1, 25)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/1305#art:2~2: annex
theorem art_repeat_db5b23d24ad1 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 10)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/1414#art:1~2: annex (+ 1 more)
theorem art_repeat_7bd0dcf48326 : RepeatDefect [(1, 1), (1, 2), (2, 36)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/153#art:1~2: annex
theorem art_repeat_3314af7bfd4d : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 44)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/197#art:1~2: annex
theorem art_repeat_424514bdd63e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 9), (11, 60)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/461#art:1~2: annex (+ 1 more)
theorem art_repeat_26b0bae35cd5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 9)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1641#art:1~2: annex
theorem art_repeat_070f14c8f5b5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 5), (7, 7)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1690#art:1~2: annex
theorem art_repeat_d6cd8243ee72 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 11)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1842#art:1~2: annex (+ 1 more)
theorem art_repeat_c124bca4fca2 : RepeatDefect [(1, 1), (1, 61)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1930#art:1~2: annex (+ 6 more)
theorem art_repeat_ee738c4f92df : RepeatDefect [(1, 1), (1, 30)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1988#art:1~2: annex
theorem art_repeat_1dd449996203 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 8), (8, 8)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (20, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/557#art:1~2: annex
theorem art_repeat_bb424ea7110b : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 24), (24, 24), (24, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 29), (29, 29), (29, 30), (30, 30), (30, 31), (31, 31), (31, 32), (32, 32), (32, 33), (33, 47)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (11, 4), (13, 5), (14, 5), (16, 6), (17, 6), (19, 7), (20, 7), (22, 8), (23, 8), (25, 9), (26, 9), (28, 10), (29, 10), (31, 11), (32, 11), (34, 12), (35, 12), (37, 13), (38, 13), (40, 14), (41, 14), (43, 15), (44, 15), (46, 16), (47, 16), (49, 17), (50, 17), (52, 18), (53, 18), (55, 19), (56, 19), (58, 20), (59, 20), (61, 21), (62, 21), (64, 22), (65, 22), (67, 23), (68, 23), (70, 24), (71, 24), (73, 25), (74, 25), (76, 26), (77, 26), (79, 27), (80, 27), (82, 28), (83, 28), (85, 29), (86, 29), (88, 30), (89, 30), (91, 31), (92, 31), (94, 32), (95, 32), (97, 33)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/1030#art:1~2: annex (+ 2 more)
theorem art_repeat_79f27be51f39 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 7)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/1040#art:1~2: annex (+ 4 more)
theorem art_repeat_0cc6d57e0bcc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 8)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/458#art:1~2: annex (+ 16 more)
theorem art_repeat_304d181d188e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 10)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/629#art:1~2: annex
theorem art_repeat_3d6baf815e1e : RepeatDefect [(1, 1), (1, 2), (2, 62)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1198#art:1~2: annex
theorem art_repeat_c0a44778d64d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7), (9, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1515#art:1~2: annex (+ 13 more)
theorem art_repeat_f53c2a6bdbf5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 6)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/921#art:1~2: annex
theorem art_repeat_d972244ea65f : RepeatDefect [(1, 1), (1, 2), (2, 6), (8, 117)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/1046#art:1~2: annex (+ 1 more)
theorem art_repeat_a9995ee8d9da : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 8)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/115#art:1~2: annex (+ 1 more)
theorem art_repeat_76b6ef2e9154 : RepeatDefect [(1, 1), (1, 75)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/1530#art:1~2: annex
theorem art_repeat_9f87bdbd57e7 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 9), (9, 10), (10, 12)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (19, 9), (21, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/1715#art:1~2: annex
theorem art_repeat_2b8aaf45782a : RepeatDefect [(1, 1), (1, 2), (2, 22), (24, 24)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/1720#art:1~2: annex (+ 4 more)
theorem art_repeat_260a449315b9 : RepeatDefect [(1, 1), (1, 21)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/723#art:1~2: annex (+ 3 more)
theorem art_repeat_c10f0a629bf1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 48)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/1074#art:1~2: annex
theorem art_repeat_a9a5dcc6b080 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 12)]
    [(0, 1), (1, 1), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/1302#art:1~2: annex (+ 16 more)
theorem art_repeat_28249ff850f7 : RepeatDefect [(1, 1), (1, 2), (2, 12)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/203#art:1~2: annex (+ 4 more)
theorem art_repeat_2ab0f96e58ed : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 7)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/265#art:1~2: annex
theorem art_repeat_15ec32b1c239 : RepeatDefect [(1, 1), (1, 2), (2, 61)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/482#art:1~2: annex
theorem art_repeat_6115c52dba71 : RepeatDefect [(1, 1), (1, 2), (2, 77)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/579#art:1~2: annex
theorem art_repeat_2bc9e3f3c079 : RepeatDefect [(1, 1), (1, 122)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/906#art:1~2: annex (+ 2 more)
theorem art_repeat_2424efc615e8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/1008#art:1~2: annex (+ 7 more)
theorem art_repeat_7d55f1e34edc : RepeatDefect [(1, 1), (1, 2), (2, 40)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/1063#art:1~2: annex (+ 10 more)
theorem art_repeat_a87d25b983b8 : RepeatDefect [(1, 1), (1, 2), (2, 5)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/1170#art:1~2: annex (+ 18 more)
theorem art_repeat_b40a35429b6f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 11)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/1304#art:1~2: annex (+ 18 more)
theorem art_repeat_2f7dba740cc9 : RepeatDefect [(1, 1), (1, 12)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/1435#art:1~2: annex (+ 2 more)
theorem art_repeat_396ec6f31bb2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 5)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/362#art:1~2: annex (+ 1 more)
theorem art_repeat_c72992bc8eaf : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 10)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/802#art:1~2: annex
theorem art_repeat_69dfc534e9fa : RepeatDefect [(1, 1), (1, 1), (1, 13)]
    [(0, 1), (1, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/1430#art:1~2: annex (+ 2 more)
theorem art_repeat_23cf04524cdd : RepeatDefect [(1, 1), (1, 38)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/1454#art:1~2: annex
theorem art_repeat_f6cbaa701b2d : RepeatDefect [(1, 1), (1, 5), (7, 13)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/800#art:1~2: annex (+ 13 more)
theorem art_repeat_e8704b44fe77 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 11)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/1256#art:1~2: annex
theorem art_repeat_be9f7b6de998 : RepeatDefect [(1, 1), (1, 116)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1972/445#convenzione-assitente-presso-la-cattedra:di/art:1~2: annex
theorem art_repeat_ae62d46efbf5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 6)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1972/634#art:2~2: annex
theorem art_repeat_2c82b57e8059 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 81)]
    [(1, 2), (3, 3), (5, 4), (7, 5), (9, 6), (11, 7), (13, 8), (15, 9), (17, 10), (19, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1972/979#art:1~2: annex (+ 1 more)
theorem art_repeat_7ce7a7d21b79 : RepeatDefect [(1, 1), (1, 26)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1974/464#art:1~2: annex (+ 1 more)
theorem art_repeat_70e15b88ce6c : RepeatDefect [(1, 1), (1, 80)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1975/452#art:1~2: annex (+ 1 more)
theorem art_repeat_c5abaa9f2f27 : RepeatDefect [(1, 1), (1, 2), (2, 35)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1975/965#art:1~2: annex (+ 9 more)
theorem art_repeat_37e369b88fea : RepeatDefect [(1, 1), (1, 10)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1976/1077#art:1~2: annex
theorem art_repeat_f4a755bd8109 : RepeatDefect [(1, 1), (1, 158)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1976/1082#art:1~2: annex
theorem art_repeat_28fcfb005f46 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 11)]
    [(0, 1), (1, 1), (3, 2), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/1020#art:1~2: annex
theorem art_repeat_ca3692353122 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 10)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/894#art:1~2: annex
theorem art_repeat_e0cd1aa0f245 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 4)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1978/530#art:1~2: annex
theorem art_repeat_d241bb3b7b26 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 6)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/263#art:1~2: annex
theorem art_repeat_304c183a570a : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 35)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/575#art:1~2: annex
theorem art_repeat_936cd788f242 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 27)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (9, 3), (10, 3), (11, 3), (13, 4), (14, 4), (15, 4), (17, 5), (19, 6), (21, 7), (23, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/718#art:1~2: annex (+ 6 more)
theorem art_repeat_dfaedaae2389 : RepeatDefect [(1, 1), (1, 32)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/549#art:1~2: annex (+ 4 more)
theorem art_repeat_c76fc49bf340 : RepeatDefect [(1, 1), (1, 27)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1981/1131#art:1~2: annex
theorem art_repeat_6ef30d804f86 : RepeatDefect [(1, 1), (1, 81)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1982/900#art:1~2: annex (+ 9 more)
theorem art_repeat_b1111068dbb6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 22)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1983/347#art:1~2: annex (+ 1 more)
theorem art_repeat_fd7ffa0587fb : RepeatDefect [(1, 1), (1, 2), (2, 44)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1983/412#art:1~2: annex
theorem art_repeat_49a3771e29ba : RepeatDefect [(1, 1), (1, 58)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1983/837#art:1~2: annex
theorem art_repeat_bc4769c7d506 : RepeatDefect [(1, 1), (1, 2), (2, 168)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/286#art:1~2: annex (+ 7 more)
theorem art_repeat_ee33fc153699 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 17)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/523#art:1~2: annex
theorem art_repeat_026ff1a703a6 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 24), (24, 24), (24, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 29), (29, 29), (29, 30), (30, 30), (30, 31), (31, 31), (31, 32), (32, 32), (32, 33), (33, 33), (33, 34), (34, 34), (34, 35), (35, 35), (35, 36), (36, 36), (36, 37), (37, 37), (37, 38), (38, 38), (38, 39), (39, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 64)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (24, 5), (25, 5), (26, 5), (27, 5), (28, 5), (30, 6), (31, 6), (32, 6), (33, 6), (34, 6), (36, 7), (37, 7), (39, 8), (40, 8), (42, 9), (43, 9), (45, 10), (46, 10), (48, 11), (49, 11), (51, 12), (52, 12), (54, 13), (55, 13), (57, 14), (58, 14), (60, 15), (61, 15), (63, 16), (64, 16), (66, 17), (67, 17), (69, 18), (70, 18), (72, 19), (73, 19), (75, 20), (76, 20), (78, 21), (79, 21), (81, 22), (82, 22), (84, 23), (85, 23), (87, 24), (88, 24), (90, 25), (91, 25), (93, 26), (94, 26), (96, 27), (97, 27), (99, 28), (100, 28), (102, 29), (103, 29), (105, 30), (106, 30), (108, 31), (109, 31), (111, 32), (112, 32), (114, 33), (115, 33), (117, 34), (118, 34), (120, 35), (121, 35), (123, 36), (124, 36), (126, 37), (127, 37), (129, 38), (130, 38), (132, 39), (133, 39), (135, 40), (137, 41), (139, 42), (141, 43), (143, 44), (145, 45)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/884#art:1~2: annex (+ 1 more)
theorem art_repeat_9dab726ee61f : RepeatDefect [(1, 1), (1, 46)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1987/184#art:1~2: annex
theorem art_repeat_1417530492dc : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 12)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1987/292#art:1~2: annex
theorem art_repeat_67916acab0f3 : RepeatDefect [(1, 1), (1, 24)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1987/501#art:1~2: annex (+ 3 more)
theorem art_repeat_8a732f870ada : RepeatDefect [(1, 1), (1, 50)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1987/515#art:1~2: annex (+ 4 more)
theorem art_repeat_f8d0ff3b589e : RepeatDefect [(1, 1), (1, 48)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1988/177#art:1~2: annex (+ 1 more)
theorem art_repeat_1a2450df0366 : RepeatDefect [(1, 1), (1, 55)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1988/352#art:1~2: annex (+ 8 more)
theorem art_repeat_7b5bb3a98eb5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 29)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1988/358#art:1~2: annex
theorem art_repeat_6caeeac89dd7 : RepeatDefect [(1, 1), (1, 60)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1988/367#art:1~2: annex (+ 1 more)
theorem art_repeat_c9af951b394f : RepeatDefect [(1, 1), (1, 2), (2, 32)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1990/451#art:1~2: annex
theorem art_repeat_a505e28bed97 : RepeatDefect [(1, 1), (1, 133)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1994/375#art:1~2: annex
theorem art_repeat_ff774fc6b1d6 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 10), (10, 11), (11, 11), (11, 11), (11, 11), (11, 11), (11, 12), (12, 12), (12, 12), (12, 12), (12, 12), (12, 13), (13, 13), (13, 13), (13, 13), (13, 13), (13, 14), (14, 14), (14, 14), (14, 14), (14, 15), (15, 15), (15, 15), (15, 15), (15, 16), (16, 16), (16, 16), (16, 16), (16, 17), (17, 17), (17, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 24), (24, 24), (24, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 29), (29, 29), (29, 30), (30, 30), (30, 31), (31, 31), (31, 32), (32, 32), (32, 33), (33, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 69), (73, 89), (92, 94)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (8, 2), (9, 2), (10, 2), (11, 2), (12, 2), (14, 3), (15, 3), (16, 3), (17, 3), (18, 3), (20, 4), (21, 4), (22, 4), (23, 4), (24, 4), (26, 5), (27, 5), (28, 5), (29, 5), (30, 5), (32, 6), (33, 6), (34, 6), (35, 6), (36, 6), (38, 7), (39, 7), (40, 7), (41, 7), (42, 7), (44, 8), (45, 8), (46, 8), (47, 8), (48, 8), (50, 9), (51, 9), (52, 9), (53, 9), (54, 9), (56, 10), (57, 10), (58, 10), (59, 10), (60, 10), (62, 11), (63, 11), (64, 11), (65, 11), (66, 11), (68, 12), (69, 12), (70, 12), (71, 12), (72, 12), (74, 13), (75, 13), (76, 13), (77, 13), (78, 13), (80, 14), (81, 14), (82, 14), (83, 14), (85, 15), (86, 15), (87, 15), (88, 15), (90, 16), (91, 16), (92, 16), (93, 16), (95, 17), (96, 17), (97, 17), (98, 17), (100, 18), (101, 18), (103, 19), (104, 19), (106, 20), (107, 20), (109, 21), (110, 21), (112, 22), (113, 22), (115, 23), (116, 23), (118, 24), (119, 24), (121, 25), (122, 25), (124, 26), (125, 26), (127, 27), (128, 27), (130, 28), (131, 28), (133, 29), (134, 29), (136, 30), (137, 30), (139, 31), (140, 31), (142, 32), (143, 32), (145, 33), (146, 33), (148, 34), (150, 35), (152, 36), (154, 37), (156, 38), (158, 39), (160, 40), (162, 41), (164, 42), (166, 43), (168, 44), (170, 45), (172, 46), (174, 47), (176, 48), (178, 49), (180, 50), (182, 51), (184, 52), (186, 53), (188, 54), (190, 55), (192, 56), (194, 57), (196, 58), (198, 59)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1996/484#art:1~2: annex
theorem art_repeat_fc4aef9ac3d9 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 74)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (9, 3), (10, 3), (11, 3), (13, 4), (14, 4), (15, 4), (17, 5), (18, 5), (19, 5), (21, 6), (22, 6), (23, 6), (25, 7), (26, 7), (27, 7), (29, 8), (30, 8), (32, 9), (34, 10), (36, 11), (38, 12), (40, 13), (42, 14), (44, 15), (46, 16), (48, 17), (50, 18), (52, 19), (54, 20), (56, 21), (58, 22), (60, 23), (62, 24), (64, 25), (66, 26), (68, 27)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1996/500#art:1~2: annex
theorem art_repeat_80c3c12c1b76 : RepeatDefect [(1, 1), (1, 45)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1997/98#art:1~2: annex
theorem art_repeat_4019ca22837f : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 11), (11, 11), (11, 11), (11, 11), (11, 12), (12, 12), (12, 12), (12, 12), (12, 13), (13, 13), (13, 13), (13, 14), (14, 14), (14, 14), (14, 15), (15, 15), (15, 15), (15, 16), (16, 16), (16, 16), (16, 17), (17, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 24), (24, 24), (24, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 29), (29, 29), (29, 30), (30, 30), (30, 31), (31, 31), (31, 32), (32, 32), (32, 33), (33, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 60)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (11, 3), (12, 3), (13, 3), (14, 3), (16, 4), (17, 4), (18, 4), (19, 4), (21, 5), (22, 5), (23, 5), (24, 5), (26, 6), (27, 6), (28, 6), (29, 6), (31, 7), (32, 7), (33, 7), (34, 7), (36, 8), (37, 8), (38, 8), (39, 8), (41, 9), (42, 9), (43, 9), (44, 9), (46, 10), (47, 10), (48, 10), (49, 10), (51, 11), (52, 11), (53, 11), (54, 11), (56, 12), (57, 12), (58, 12), (59, 12), (61, 13), (62, 13), (63, 13), (65, 14), (66, 14), (67, 14), (69, 15), (70, 15), (71, 15), (73, 16), (74, 16), (75, 16), (77, 17), (78, 17), (79, 17), (81, 18), (82, 18), (84, 19), (85, 19), (87, 20), (88, 20), (90, 21), (91, 21), (93, 22), (94, 22), (96, 23), (97, 23), (99, 24), (100, 24), (102, 25), (103, 25), (105, 26), (106, 26), (108, 27), (109, 27), (111, 28), (112, 28), (114, 29), (115, 29), (117, 30), (118, 30), (120, 31), (121, 31), (123, 32), (124, 32), (126, 33), (127, 33), (129, 34), (131, 35), (133, 36), (135, 37), (137, 38), (139, 39), (141, 40), (143, 41), (145, 42), (147, 43)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1998/371#art:1~2: annex
theorem art_repeat_e9336590888b : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 18)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/272#art:1~2: annex
theorem art_repeat_fff9cb901501 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 56)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (12, 5), (14, 6), (16, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/396#art:70~2: suffix or variant
theorem art_repeat_57439b4e6b38 : RepeatDefect [(1, 70), (70, 70), (70, 70), (70, 70), (70, 70), (70, 110)]
    [(69, 70), (70, 70), (71, 70), (72, 70), (73, 70)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2001/176#art:1~2: suffix or variant
theorem art_repeat_4b9084624639 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 10)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2010/90#art:941~2: suffix or variant
theorem art_repeat_1daf7bdb2daf : RepeatDefect [(1, 941), (941, 941), (941, 941), (941, 941), (941, 941), (941, 941), (941, 941), (941, 1126)]
    [(940, 941), (941, 941), (942, 941), (943, 941), (944, 941), (945, 941), (946, 941)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2024/186#art:1~2: annex
theorem art_repeat_839136c00c6b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 13)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1926/1140#art:1~2: annex
theorem art_repeat_a0c0afc18f40 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 26)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1926/1866#art:1~2: annex
theorem art_repeat_3744ae23d5a4 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 39)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12), (25, 13), (27, 14), (29, 15), (31, 16), (33, 17), (35, 18), (37, 19)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1926/1867#art:1~2: annex
theorem art_repeat_c66f7fe48ad8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 71)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12), (25, 13), (27, 14), (29, 15), (31, 16), (33, 17), (35, 18), (37, 19), (39, 20), (41, 21), (43, 22), (45, 23), (47, 24), (49, 25), (51, 26), (53, 27), (55, 28), (57, 29), (59, 30), (61, 31), (63, 32), (65, 33), (67, 34), (69, 35), (71, 36), (73, 37), (75, 38), (77, 39), (79, 40), (81, 41), (83, 42), (85, 43), (87, 44), (89, 45), (91, 46), (93, 47), (95, 48), (97, 49), (99, 50), (101, 51), (103, 52)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1926/955#art:1~2: annex
theorem art_repeat_2b8bf6e618c4 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 17)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (11, 3), (12, 3), (13, 3), (14, 3), (16, 4), (17, 4), (18, 4), (19, 4), (21, 5), (22, 5), (24, 6), (26, 7), (28, 8), (30, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1928/1322#art:1~2: annex
theorem art_repeat_ed5372c83ab3 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 15)]
    [(0, 1), (1, 1), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1928/1481#art:1~2: annex
theorem art_repeat_a4135273bd12 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 28)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1929/810#art:1~2: annex
theorem art_repeat_08ebbef1eb03 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 45)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16), (36, 17), (38, 18), (40, 19), (42, 20), (44, 21), (46, 22), (48, 23), (50, 24), (52, 25), (54, 26), (56, 27)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1950/1100#art:1~2: annex (+ 15 more)
theorem art_repeat_bbc95fc99953 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 6)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1950/934#art:1~2: annex (+ 8 more)
theorem art_repeat_cea208a13d21 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 26)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1950/97#art:1~2: annex (+ 13 more)
theorem art_repeat_a9a7f099a1e3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 19)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1951/1637#art:1~2: annex
theorem art_repeat_be9f790655ea : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 22)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1954/1104#art:1~2: annex (+ 1 more)
theorem art_repeat_6c1142a52488 : RepeatDefect [(1, 1), (1, 2), (2, 46)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1954/823#art:1~2: annex
theorem art_repeat_38102a1441fa : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 40)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1956/1123#art:1~2: annex
theorem art_repeat_c2a993cf8554 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 50)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1956/324#art:1~2: annex (+ 4 more)
theorem art_repeat_edbfc5366219 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1957/1203#art:1~2: annex
theorem art_repeat_d62488e1565a : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 60), (60, 61), (61, 62), (62, 63), (63, 64), (64, 65), (65, 66), (66, 67), (67, 68), (68, 69), (69, 70), (70, 71), (71, 72), (72, 73), (73, 74), (74, 75), (75, 76), (76, 77), (77, 78), (78, 79), (79, 80), (80, 81), (81, 82), (82, 83), (83, 84), (84, 85), (85, 86), (86, 87), (87, 88), (88, 89), (89, 90), (90, 91), (91, 92), (92, 93), (93, 94), (94, 95), (95, 96), (96, 97), (97, 98), (98, 99), (99, 100), (100, 101), (101, 102), (102, 103), (103, 104), (104, 105), (105, 106), (106, 107), (107, 108), (108, 109), (109, 110), (110, 111), (111, 112), (112, 113), (113, 114), (114, 115), (115, 116), (116, 117), (117, 118), (118, 119), (119, 120), (120, 121), (121, 122), (122, 123), (123, 124), (124, 125), (125, 126), (126, 127), (127, 128), (128, 129), (129, 130), (130, 131), (131, 132), (132, 133), (133, 134), (134, 135), (135, 136), (136, 137), (137, 138), (138, 139), (139, 140), (140, 141), (141, 142), (142, 143), (143, 144), (144, 145), (145, 146), (146, 147), (147, 148), (148, 149), (149, 150), (150, 151), (151, 152), (152, 153), (153, 154), (154, 155), (155, 156), (156, 157), (157, 158), (158, 159), (159, 160), (160, 161), (161, 162), (162, 163), (163, 164), (164, 165), (165, 166), (166, 167), (167, 168), (168, 169), (169, 170), (170, 171), (171, 172), (172, 173), (173, 174), (174, 175), (175, 176), (176, 177), (177, 178), (178, 179), (179, 180), (180, 181), (181, 182), (182, 183), (183, 184), (184, 185), (185, 186), (186, 187), (187, 188), (188, 189), (189, 190), (190, 191), (191, 192), (192, 193), (193, 194), (194, 195), (195, 196), (196, 197), (197, 198), (198, 199), (199, 200), (200, 201), (201, 202), (202, 203), (203, 204), (204, 205), (205, 206), (206, 207), (207, 208), (208, 209), (209, 210), (210, 211), (211, 212), (212, 213), (213, 214), (214, 215), (215, 216), (216, 217), (217, 218), (218, 219), (219, 220), (220, 221), (221, 222), (222, 223), (223, 224), (224, 225), (225, 248)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (18, 5), (20, 6), (21, 6), (22, 6), (24, 7), (25, 7), (27, 8), (28, 8), (30, 9), (31, 9), (33, 10), (34, 10), (36, 11), (37, 11), (39, 12), (40, 12), (42, 13), (43, 13), (45, 14), (46, 14), (48, 15), (49, 15), (51, 16), (52, 16), (54, 17), (55, 17), (57, 18), (59, 19), (61, 20), (63, 21), (65, 22), (67, 23), (69, 24), (71, 25), (73, 26), (75, 27), (77, 28), (79, 29), (81, 30), (83, 31), (85, 32), (87, 33), (89, 34), (91, 35), (93, 36), (95, 37), (97, 38), (99, 39), (101, 40), (103, 41), (105, 42), (107, 43), (109, 44), (111, 45), (113, 46), (115, 47), (117, 48), (119, 49), (121, 50), (123, 51), (125, 52), (127, 53), (129, 54), (131, 55), (133, 56), (135, 57), (137, 58), (139, 59), (141, 60), (143, 61), (145, 62), (147, 63), (149, 64), (151, 65), (153, 66), (155, 67), (157, 68), (159, 69), (161, 70), (163, 71), (165, 72), (167, 73), (169, 74), (171, 75), (173, 76), (175, 77), (177, 78), (179, 79), (181, 80), (183, 81), (185, 82), (187, 83), (189, 84), (191, 85), (193, 86), (195, 87), (197, 88), (199, 89), (201, 90), (203, 91), (205, 92), (207, 93), (209, 94), (211, 95), (213, 96), (215, 97), (217, 98), (219, 99), (221, 100), (223, 101), (225, 102), (227, 103), (229, 104), (231, 105), (233, 106), (235, 107), (237, 108), (239, 109), (241, 110), (243, 111), (245, 112), (247, 113), (249, 114), (251, 115), (253, 116), (255, 117), (257, 118), (259, 119), (261, 120), (263, 121), (265, 122), (267, 123), (269, 124), (271, 125), (273, 126), (275, 127), (277, 128), (279, 129), (281, 130), (283, 131), (285, 132), (287, 133), (289, 134), (291, 135), (293, 136), (295, 137), (297, 138), (299, 139), (301, 140), (303, 141), (305, 142), (307, 143), (309, 144), (311, 145), (313, 146), (315, 147), (317, 148), (319, 149), (321, 150), (323, 151), (325, 152), (327, 153), (329, 154), (331, 155), (333, 156), (335, 157), (337, 158), (339, 159), (341, 160), (343, 161), (345, 162), (347, 163), (349, 164), (351, 165), (353, 166), (355, 167), (357, 168), (359, 169), (361, 170), (363, 171), (365, 172), (367, 173), (369, 174), (371, 175), (373, 176), (375, 177), (377, 178), (379, 179), (381, 180), (383, 181), (385, 182), (387, 183), (389, 184), (391, 185), (393, 186), (395, 187), (397, 188), (399, 189), (401, 190), (403, 191), (405, 192), (407, 193), (409, 194), (411, 195), (413, 196), (415, 197), (417, 198), (419, 199), (421, 200), (423, 201), (425, 202), (427, 203), (429, 204), (431, 205), (433, 206), (435, 207), (437, 208), (439, 209), (441, 210), (443, 211), (445, 212), (447, 213), (449, 214), (451, 215), (453, 216), (455, 217), (457, 218), (459, 219), (461, 220), (463, 221), (465, 222), (467, 223), (469, 224), (471, 225)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1957/137#art:1~2: annex (+ 13 more)
theorem art_repeat_2b27744ff71f : RepeatDefect [(1, 1), (1, 2), (2, 29)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1957/8#art:1~2: annex (+ 15 more)
theorem art_repeat_e52c65d93dd5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 12)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1957/801#art:1~2: annex (+ 4 more)
theorem art_repeat_a834b574ee53 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 27)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1957/843#art:1~2: annex
theorem art_repeat_6be09b07de26 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1958/122#art:1~2: annex (+ 2 more)
theorem art_repeat_236aeeb2ea4c : RepeatDefect [(1, 1), (1, 2), (2, 33)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1958/204#art:1~2: annex (+ 2 more)
theorem art_repeat_06aff692c43c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 47)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1958/215#art:1~2: annex (+ 6 more)
theorem art_repeat_d3e0ccade650 : RepeatDefect [(1, 1), (1, 2), (2, 20)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1958/348#art:1~2: annex
theorem art_repeat_8e0a58a064db : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 33)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (16, 6), (18, 7), (20, 8), (22, 9), (24, 10), (26, 11), (28, 12), (30, 13), (32, 14), (34, 15), (36, 16), (38, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1959/621#art:1~2: annex (+ 17 more)
theorem art_repeat_a271902ed43c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 18)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1960/102#art:1~2: annex
theorem art_repeat_d27c95dc8400 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 32)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8), (19, 9), (21, 10), (23, 11), (25, 12), (27, 13), (29, 14), (31, 15), (33, 16), (35, 17), (37, 18), (39, 19), (41, 20), (43, 21), (45, 22), (47, 23)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1960/885#art:1~2: annex (+ 2 more)
theorem art_repeat_aa8b6971b2ca : RepeatDefect [(1, 1), (1, 2), (2, 43)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1961/1376#art:1~2: annex (+ 1 more)
theorem art_repeat_6616fd3149ce : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 3)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1961/732#art:1~2: annex (+ 29 more)
theorem art_repeat_476fa59b86ee : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 13)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1962/367#art:1~2: annex
theorem art_repeat_523aaf81b14d : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 36)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (17, 6), (18, 6), (20, 7), (22, 8), (24, 9), (26, 10), (28, 11), (30, 12), (32, 13), (34, 14), (36, 15), (38, 16), (40, 17), (42, 18), (44, 19), (46, 20), (48, 21), (50, 22), (52, 23), (54, 24), (56, 25), (58, 26)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1963/1781#art:1~2: annex (+ 1 more)
theorem art_repeat_0821c99eda99 : RepeatDefect [(1, 1), (1, 2), (2, 27)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1963/38#art:1~2: annex
theorem art_repeat_401b88f1ae74 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 22)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8), (19, 9), (21, 10), (23, 11), (25, 12), (27, 13), (29, 14), (31, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1963/404#art:1~2: annex (+ 8 more)
theorem art_repeat_a8bbb379d168 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1963/469#art:1~2: annex (+ 3 more)
theorem art_repeat_e7cb0e64ee95 : RepeatDefect [(1, 1), (1, 2), (2, 31)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1963/509#art:1~2: annex (+ 3 more)
theorem art_repeat_84445c241eaf : RepeatDefect [(1, 1), (1, 2), (2, 51)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1964/406#art:1~2: annex
theorem art_repeat_d7baa1e3e762 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 64)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1964/891#art:1~2: annex
theorem art_repeat_d6b1e3904bfa : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 7)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1964/959#art:1~2: annex (+ 2 more)
theorem art_repeat_ca360d098db4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 33)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1965/920#art:1~2: annex (+ 1 more)
theorem art_repeat_005634d193bd : RepeatDefect [(1, 1), (1, 2), (2, 60)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1966/437#art:1~2: annex
theorem art_repeat_38098470f451 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 39)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10), (22, 11), (24, 12), (26, 13), (28, 14), (30, 15), (32, 16), (34, 17), (36, 18), (38, 19), (40, 20), (42, 21), (44, 22)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1966/794#art:1~2: annex (+ 11 more)
theorem art_repeat_a766ec3105a3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 16)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1968/308#art:1~2: annex (+ 2 more)
theorem art_repeat_564683b66bcc : RepeatDefect [(1, 1), (1, 2), (2, 42)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1968/533#art:1~2: annex (+ 4 more)
theorem art_repeat_4e574b93573d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 35)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1970/1048#art:1~2: annex
theorem art_repeat_f5960c7d317e : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 66)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17), (39, 18), (41, 19), (43, 20), (45, 21), (47, 22), (49, 23), (51, 24), (53, 25), (55, 26)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1970/1093#art:1~2: annex
theorem art_repeat_e8c16f3237ee : RepeatDefect [(1, 1), (1, 2), (2, 75)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1970/1185#art:1~2: annex
theorem art_repeat_61390e5181d0 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 13)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1970/373#art:1~2: annex
theorem art_repeat_5c5393eabf66 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1971/799#art:1~2: annex (+ 1 more)
theorem art_repeat_db157d6a3524 : RepeatDefect [(1, 1), (1, 2), (2, 50)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1971/804#art:1~2: annex (+ 1 more)
theorem art_repeat_b8f6270f8210 : RepeatDefect [(1, 1), (1, 2), (2, 68)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1971/816#art:1~2: annex
theorem art_repeat_4bff52b087e2 : RepeatDefect [(1, 1), (1, 2), (2, 101)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1971/979#art:1~2: annex
theorem art_repeat_87090e2d30b1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 9)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1972/878#art:1~2: annex (+ 1 more)
theorem art_repeat_ca4168fd56f1 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 22)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1973/222#art:1~2: annex
theorem art_repeat_f0ca1a35c9de : RepeatDefect [(1, 1), (1, 2), (2, 52)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1973/304#art:1~2: annex (+ 5 more)
theorem art_repeat_f827b6ee3384 : RepeatDefect [(1, 1), (1, 2), (2, 22)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1973/506#art:1~2: annex
theorem art_repeat_3b6f0a2b8d39 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 56)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1973/527#art:1~2: annex (+ 5 more)
theorem art_repeat_4cffae16cc24 : RepeatDefect [(1, 1), (1, 2), (2, 30)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1973/866#art:1~2: annex (+ 2 more)
theorem art_repeat_39c0594e1613 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 34)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/109#art:1~2: annex (+ 10 more)
theorem art_repeat_8b0f940d64dd : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/112#art:1~2: annex
theorem art_repeat_9dcc5355b2ba : RepeatDefect [(1, 1), (1, 2), (2, 85)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/194#art:1~2: annex (+ 23 more)
theorem art_repeat_28427c288a8b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 31)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/319#art:1~2: annex
theorem art_repeat_b34119077817 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 27)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (19, 6), (20, 6), (22, 7), (23, 7), (25, 8), (26, 8), (28, 9), (29, 9), (31, 10), (32, 10), (34, 11), (35, 11), (37, 12), (38, 12), (40, 13), (41, 13), (43, 14), (44, 14), (46, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#art:1~2: annex (+ 17 more)
theorem art_repeat_ddde11b7fe23 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 15)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/382#art:1~2: annex
theorem art_repeat_f9627dd2a79b : RepeatDefect [(1, 1), (1, 2), (2, 45)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/407#art:1~2: annex
theorem art_repeat_edc0252670a8 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 10), (10, 11), (11, 11), (11, 11), (11, 11), (11, 12), (12, 12), (12, 12), (12, 12), (12, 13), (13, 13), (13, 13), (13, 13), (13, 14), (14, 14), (14, 14), (14, 14), (14, 15), (15, 15), (15, 15), (15, 15), (15, 16), (16, 16), (16, 16), (16, 16), (16, 17), (17, 18)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (24, 5), (25, 5), (26, 5), (27, 5), (28, 5), (30, 6), (31, 6), (32, 6), (33, 6), (34, 6), (36, 7), (37, 7), (38, 7), (39, 7), (40, 7), (42, 8), (43, 8), (44, 8), (45, 8), (47, 9), (48, 9), (49, 9), (50, 9), (52, 10), (53, 10), (54, 10), (55, 10), (57, 11), (58, 11), (59, 11), (60, 11), (62, 12), (63, 12), (64, 12), (65, 12), (67, 13), (68, 13), (69, 13), (70, 13), (72, 14), (73, 14), (74, 14), (75, 14), (77, 15), (78, 15), (79, 15), (80, 15), (82, 16), (83, 16), (84, 16), (85, 16), (87, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/412#art:1~2: annex
theorem art_repeat_ccf913702b3b : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 51)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10), (22, 11), (24, 12), (26, 13), (28, 14), (30, 15), (32, 16), (34, 17), (36, 18), (38, 19), (40, 20), (42, 21), (44, 22)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/583#art:1~2: annex
theorem art_repeat_9147306fee83 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 28)]
    [(0, 1), (1, 1), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/722#art:1~2: annex
theorem art_repeat_918227b0f746 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 41)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/87#art:1~2: annex
theorem art_repeat_b0183e8e3943 : RepeatDefect [(1, 1), (1, 2), (2, 47)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1974/880#art:1~2: annex
theorem art_repeat_ca0984a56223 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 60)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/107#art:1~2: annex
theorem art_repeat_83f2e2b56263 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 4)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/127#art:1~2: annex (+ 1 more)
theorem art_repeat_5001185191d9 : RepeatDefect [(1, 1), (1, 2), (2, 56)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/395#art:1~2: annex (+ 1 more)
theorem art_repeat_8ddee436d346 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 77)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/398#art:1~2: annex
theorem art_repeat_29eb6677c026 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 98)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10), (22, 11), (24, 12), (26, 13), (28, 14), (30, 15), (32, 16), (34, 17), (36, 18), (38, 19), (40, 20), (42, 21), (44, 22), (46, 23), (48, 24), (50, 25)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/432#art:1~2: annex
theorem art_repeat_fc09ed4214db : RepeatDefect [(1, 1), (1, 2), (2, 57)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/692#art:1~2: annex
theorem art_repeat_327f89b56611 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 70)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/86#art:1~2: annex (+ 5 more)
theorem art_repeat_1bec01ef9629 : RepeatDefect [(1, 1), (1, 2), (2, 24)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1975/873#art:1~2: annex (+ 1 more)
theorem art_repeat_ac04eac85914 : RepeatDefect [(1, 1), (1, 2), (2, 26)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1976/11#art:1~2: annex
theorem art_repeat_7b4f16c88109 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 94)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17), (39, 18), (41, 19), (43, 20), (45, 21), (47, 22), (49, 23), (51, 24), (53, 25), (55, 26), (57, 27), (59, 28), (61, 29), (63, 30), (65, 31), (67, 32), (69, 33), (71, 34)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1976/174#art:1~2: annex
theorem art_repeat_1d9c1cede992 : RepeatDefect [(1, 1), (1, 2), (2, 83)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1976/323#art:1~2: annex
theorem art_repeat_5ef8246dc30b : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10), (22, 11), (24, 12), (26, 13), (28, 14), (30, 15), (32, 16), (34, 17), (36, 18), (38, 19), (40, 20), (42, 21), (44, 22), (46, 23), (48, 24), (50, 25), (52, 26), (54, 27)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1976/424#art:1~2: annex
theorem art_repeat_8c0d9d4d64b8 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 38)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2), (10, 3), (11, 3), (12, 3), (13, 3), (15, 4), (16, 4), (17, 4), (18, 4), (20, 5), (21, 5), (22, 5), (23, 5), (25, 6), (26, 6), (27, 6), (28, 6), (30, 7), (31, 7), (33, 8), (35, 9), (37, 10), (39, 11), (41, 12), (43, 13), (45, 14), (47, 15), (49, 16), (51, 17), (53, 18)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1976/427#art:1~2: annex (+ 19 more)
theorem art_repeat_38ab0ad8ea0b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1976/491#art:1~2: annex
theorem art_repeat_f777a5732480 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 18)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (17, 6), (18, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/1004#art:1~2: annex
theorem art_repeat_91d637f76a85 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 78)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/1008#art:1~2: annex
theorem art_repeat_c5ea1baa2e81 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 17)]
    [(0, 1), (1, 1), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/185#art:1~2: annex
theorem art_repeat_f607d0bfc980 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 48)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17), (39, 18), (41, 19)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/216#art:1~2: annex
theorem art_repeat_614613125193 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 26)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17), (39, 18), (41, 19), (43, 20), (45, 21), (47, 22), (49, 23), (51, 24), (53, 25), (55, 26)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/264#art:1~2: annex
theorem art_repeat_29b02d76b70c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 12), (14, 20)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/484#art:1~2: annex
theorem art_repeat_539944cd9a62 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/487#art:1~2: annex (+ 6 more)
theorem art_repeat_de67773e428a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 23)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/605#art:1~2: annex
theorem art_repeat_63f343300905 : RepeatDefect [(1, 1), (1, 2), (2, 49)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/674#art:1~2: annex
theorem art_repeat_fa2000eb29f1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 59)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/73#art:1~2: annex
theorem art_repeat_c44d74d05a1b : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 11), (11, 14)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (18, 5), (20, 6), (21, 6), (22, 6), (24, 7), (25, 7), (26, 7), (28, 8), (29, 8), (30, 8), (32, 9), (33, 9), (35, 10), (37, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/757#art:1~2: annex (+ 1 more)
theorem art_repeat_e6704354dc3c : RepeatDefect [(1, 1), (1, 2), (2, 19)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/790#art:1~2: annex
theorem art_repeat_a63cf78f5533 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 82)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1977/881#art:1~2: annex
theorem art_repeat_9d5e1fedd024 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 53)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:1~2: annex
theorem art_repeat_29e2900dd2a0 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 24), (24, 24), (24, 25), (25, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 60), (60, 61), (61, 62), (62, 63), (63, 64), (64, 65), (65, 66), (66, 67), (67, 68), (68, 69), (69, 178)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (18, 5), (20, 6), (21, 6), (22, 6), (24, 7), (25, 7), (27, 8), (28, 8), (30, 9), (31, 9), (33, 10), (34, 10), (36, 11), (37, 11), (39, 12), (40, 12), (42, 13), (43, 13), (45, 14), (46, 14), (48, 15), (49, 15), (51, 16), (52, 16), (54, 17), (55, 17), (57, 18), (58, 18), (60, 19), (61, 19), (63, 20), (64, 20), (66, 21), (67, 21), (69, 22), (70, 22), (72, 23), (73, 23), (75, 24), (76, 24), (78, 25), (79, 25), (81, 26), (83, 27), (85, 28), (87, 29), (89, 30), (91, 31), (93, 32), (95, 33), (97, 34), (99, 35), (101, 36), (103, 37), (105, 38), (107, 39), (109, 40), (111, 41), (113, 42), (115, 43), (117, 44), (119, 45), (121, 46), (123, 47), (125, 48), (127, 49), (129, 50), (131, 51), (133, 52), (135, 53), (137, 54), (139, 55), (141, 56), (143, 57), (145, 58), (147, 59), (149, 60), (151, 61), (153, 62), (155, 63), (157, 64), (159, 65), (161, 66), (163, 67), (165, 68), (167, 69)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/314#art:1~2: annex
theorem art_repeat_13b429a25d88 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 37)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10), (22, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/316#art:1~2: annex
theorem art_repeat_5098efd97969 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 7)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/478#art:1~2: annex
theorem art_repeat_1bdaf0fa7ac4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 71)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/533#art:1~2: annex (+ 21 more)
theorem art_repeat_23e4b2c7d0c1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 12)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/574#art:1~2: annex (+ 4 more)
theorem art_repeat_d5d0f06ef332 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 34)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/681#art:1~2: annex
theorem art_repeat_198ee942bec2 : RepeatDefect [(1, 1), (1, 2), (2, 55)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1978/769#art:1~2: annex
theorem art_repeat_d0e4e5946175 : RepeatDefect [(1, 1), (1, 2), (2, 34)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1979/30#art:1~2: annex
theorem art_repeat_1e5f8d940646 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 29)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (17, 6), (18, 6), (20, 7), (21, 7), (23, 8), (24, 8), (26, 9), (28, 10), (30, 11), (32, 12), (34, 13), (36, 14), (38, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1979/70#art:1~2: annex (+ 5 more)
theorem art_repeat_77896d2a7b11 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 25)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/291#art:1~2: annex (+ 37 more)
theorem art_repeat_933ee232d3c2 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 14)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/52#art:1~2: annex
theorem art_repeat_7609b62f7fbd : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 153)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/662#art:1~2: annex (+ 13 more)
theorem art_repeat_00c822a33b3c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 20)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/744#art:1~2: annex
theorem art_repeat_4ba738a81522 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 33)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (18, 5), (20, 6), (21, 6), (23, 7), (24, 7), (26, 8), (27, 8), (29, 9), (30, 9), (32, 10), (33, 10), (35, 11), (36, 11), (38, 12), (39, 12)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/841#art:1~2: annex (+ 7 more)
theorem art_repeat_785063058ed5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 4)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/887#art:1~2: annex
theorem art_repeat_9e4838671fdd : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 191)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (15, 5), (16, 5), (18, 6), (19, 6), (21, 7), (22, 7), (24, 8), (25, 8), (27, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1980/967#art:1~2: annex
theorem art_repeat_9a71cddd5995 : RepeatDefect [(1, 1), (1, 2), (2, 41)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1981/667#art:1~2: annex
theorem art_repeat_e5a6bd5c86bf : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 28)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/159#art:1~2: annex
theorem art_repeat_56b894e775f9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 69)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/286#art:1~2: annex
theorem art_repeat_28d3a887f335 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 28)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/288#art:1~2: annex (+ 2 more)
theorem art_repeat_068faad71f53 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 39)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/326#art:1~2: annex
theorem art_repeat_dbf0b8cf296a : RepeatDefect [(1, 1), (1, 2), (2, 63)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/375#art:1~2: annex (+ 17 more)
theorem art_repeat_de35205962b6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 13)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/440#art:1~2: annex
theorem art_repeat_f31c2c13ebee : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 53)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5), (12, 6), (14, 7), (16, 8), (18, 9), (20, 10), (22, 11), (24, 12), (26, 13), (28, 14), (30, 15), (32, 16), (34, 17), (36, 18), (38, 19), (40, 20), (42, 21), (44, 22), (46, 23), (48, 24), (50, 25), (52, 26), (54, 27), (56, 28), (58, 29), (60, 30), (62, 31), (64, 32), (66, 33), (68, 34), (70, 35), (72, 36), (74, 37), (76, 38), (78, 39), (80, 40), (82, 41)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1982/557#art:1~2: annex
theorem art_repeat_471c418fa543 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 12)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1983/307#art:1~2: annex
theorem art_repeat_259796111f03 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 73)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/348#art:2~2: annex
theorem art_repeat_9a59fedbc445 : RepeatDefect [(1, 2), (2, 3), (3, 6)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/583#art:1~2: annex
theorem art_repeat_b02571aaa123 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 61)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/584#art:1~2: annex
theorem art_repeat_74546300e985 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 58)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/763#art:1~2: annex (+ 14 more)
theorem art_repeat_6a89fe2e8a73 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 12)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/871#art:1~2: annex
theorem art_repeat_2a7c9a78868e : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 7)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/881#art:1~2: annex (+ 15 more)
theorem art_repeat_829a2a7f6297 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/948#art:1~2: annex
theorem art_repeat_685e1979fda7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 12)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/949#art:1~2: annex (+ 8 more)
theorem art_repeat_1e88e95aeb51 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 17)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/967#art:1~2: annex
theorem art_repeat_4105f49ed974 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 71)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/970#art:1~2: annex (+ 15 more)
theorem art_repeat_060edcaf87c0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 16)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/972#art:1~2: annex (+ 17 more)
theorem art_repeat_5ab94559255e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 29)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1984/976#art:1~2: annex
theorem art_repeat_ba571f55d37d : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 16), (16, 17), (17, 17), (17, 18), (18, 18), (18, 19), (19, 19), (19, 20), (20, 20), (20, 21), (21, 21), (21, 22), (22, 22), (22, 23), (23, 23), (23, 24), (24, 24), (24, 25), (25, 25), (25, 26), (26, 26), (26, 27), (27, 27), (27, 28), (28, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 60), (60, 61), (61, 62), (62, 66)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2), (10, 3), (11, 3), (12, 3), (13, 3), (15, 4), (16, 4), (17, 4), (18, 4), (20, 5), (21, 5), (22, 5), (24, 6), (25, 6), (26, 6), (28, 7), (29, 7), (30, 7), (32, 8), (33, 8), (34, 8), (36, 9), (37, 9), (38, 9), (40, 10), (41, 10), (43, 11), (44, 11), (46, 12), (47, 12), (49, 13), (50, 13), (52, 14), (53, 14), (55, 15), (56, 15), (58, 16), (59, 16), (61, 17), (62, 17), (64, 18), (65, 18), (67, 19), (68, 19), (70, 20), (71, 20), (73, 21), (74, 21), (76, 22), (77, 22), (79, 23), (80, 23), (82, 24), (83, 24), (85, 25), (86, 25), (88, 26), (89, 26), (91, 27), (92, 27), (94, 28), (95, 28), (97, 29), (99, 30), (101, 31), (103, 32), (105, 33), (107, 34), (109, 35), (111, 36), (113, 37), (115, 38), (117, 39), (119, 40), (121, 41), (123, 42), (125, 43), (127, 44), (129, 45), (131, 46), (133, 47), (135, 48), (137, 49), (139, 50), (141, 51), (143, 52), (145, 53), (147, 54), (149, 55), (151, 56), (153, 57), (155, 58), (157, 59), (159, 60), (161, 61), (163, 62)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/125#art:1~2: annex (+ 2 more)
theorem art_repeat_0f0f8a9e232c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 43)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/130#art:1~2: annex
theorem art_repeat_297d4319d88b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 48)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/206#art:1~2: annex
theorem art_repeat_209242909f0c : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 4), (4, 5), (5, 75)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (8, 4), (10, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/302#art:1~2: annex
theorem art_repeat_695e28ff13f8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 16)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/434#art:1~2: annex
theorem art_repeat_ab5f94098bb5 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 10)]
    [(0, 1), (1, 1), (3, 2), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/611#art:1~2: annex (+ 1 more)
theorem art_repeat_7ed2dfa1b5e5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 54)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/613#art:1~2: annex (+ 1 more)
theorem art_repeat_186e6504b5eb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 33)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/620#art:1~2: annex
theorem art_repeat_5514dc509aa1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 42)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/623#art:1~2: annex
theorem art_repeat_bec444e9487c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/718#art:1~2: annex (+ 3 more)
theorem art_repeat_382199ec858b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/762#art:1~2: annex
theorem art_repeat_86711ec3696d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 86), (88, 102)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/763#art:1~2: annex
theorem art_repeat_43264922df10 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 29)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/764#art:1~2: annex
theorem art_repeat_e9f4426d001a : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 19)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/765#art:1~2: annex
theorem art_repeat_75bd08c8041d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 95), (97, 101)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/766#art:1~2: annex (+ 6 more)
theorem art_repeat_9baf0f7c6dc9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 32)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/775#art:1~2: annex
theorem art_repeat_a8aa8e7a464c : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 403)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1985/88#art:1~2: annex (+ 1 more)
theorem art_repeat_c5cd5949559d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 47)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1986/103#art:1~2: annex (+ 1 more)
theorem art_repeat_9dd8fa2771f1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1986/265#art:1~2: annex (+ 1 more)
theorem art_repeat_2262aa1a0b37 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1986/35#art:1~2: annex
theorem art_repeat_2d41139d5e14 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 16)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1986/686#art:1~2: annex (+ 1 more)
theorem art_repeat_2412d39c0725 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 11)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1986/735#art:1~2: annex (+ 1 more)
theorem art_repeat_4277eb6e21c0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 44)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1986/81#art:1~2: annex
theorem art_repeat_df5338858a89 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 294)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16), (36, 17), (38, 18), (40, 19), (42, 20), (44, 21), (46, 22), (48, 23), (50, 24), (52, 25), (54, 26), (56, 27), (58, 28), (60, 29), (62, 30), (64, 31), (66, 32)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/134#art:1~2: annex
theorem art_repeat_2889637eef95 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 67)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/225#art:1~2: annex (+ 3 more)
theorem art_repeat_138ffbb0507d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 24)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/277#art:1~2: annex (+ 14 more)
theorem art_repeat_3d5b93d015f8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/294#art:1~2: annex (+ 21 more)
theorem art_repeat_f7d01ebda15f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/334#art:1~2: annex (+ 2 more)
theorem art_repeat_f926c467e1ad : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 25)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/503#art:1~2: annex (+ 21 more)
theorem art_repeat_e8b181064ce8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/516#art:1~2: annex
theorem art_repeat_e4dabdcb6810 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28), (56, 29), (58, 30), (60, 31), (62, 32), (64, 33), (66, 34), (68, 35), (70, 36), (72, 37), (74, 38)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1988/530#art:1~2: annex (+ 2 more)
theorem art_repeat_d5ae2f3b694d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 28)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/101#art:1~2: annex
theorem art_repeat_8fd25b6b1f91 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 34)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28), (56, 29), (58, 30), (60, 31), (62, 32), (64, 33), (66, 34)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/148#art:1~2: annex
theorem art_repeat_ac904862fbc6 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 31)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/209#art:1~2: annex
theorem art_repeat_8eb400b1ecd9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 3), (5, 17)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/396#art:1~2: annex (+ 1 more)
theorem art_repeat_bcbb6e611fcf : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 50)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/422#art:1~2: annex
theorem art_repeat_afc43f862287 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 22)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (19, 7), (21, 8), (22, 8), (24, 9), (26, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/437#art:1~2: annex
theorem art_repeat_d2158232458d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 45)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/446#art:1~2: annex (+ 2 more)
theorem art_repeat_f070e12722fb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 64)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/449#art:1~2: annex (+ 1 more)
theorem art_repeat_4e58ea851eb4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 36)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/55#art:1~2: annex
theorem art_repeat_db8167c4f21f : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 17)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/175#art:1~2: annex
theorem art_repeat_983732eb511f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 49)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/177#art:1~2: annex (+ 10 more)
theorem art_repeat_36f6eeb77ebd : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 26)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/287#art:15~2: suffix or variant
theorem art_repeat_7a335b5af687 : RepeatDefect [(1, 15), (15, 15), (15, 34)]
    [(14, 15), (15, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/336#art:1~2: annex
theorem art_repeat_7c985dc70357 : RepeatDefect [(1, 1), (1, 52)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/387#art:1~2: annex (+ 16 more)
theorem art_repeat_6a365ed7672b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/92#art:1~2: annex (+ 1 more)
theorem art_repeat_fd41c671674a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 19)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1990/97#art:1~2: annex (+ 3 more)
theorem art_repeat_a099978fd266 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 16)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1991/159#art:1~2: annex
theorem art_repeat_50916eba6e23 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (6, 8)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1991/53#art:1~2: annex
theorem art_repeat_e7ffb44ca70c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 63)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1992/196#art:1~2: annex (+ 7 more)
theorem art_repeat_8178f34d75e0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 27)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1992/198#art:1~2: annex
theorem art_repeat_a72514f8c7c1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 68)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1992/44#art:1~2: annex
theorem art_repeat_70ae9d05424b : RepeatDefect [(1, 1), (1, 86)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1992/454#art:1~2: annex
theorem art_repeat_426db85fa0e8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 53)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1992/52#art:1~2: annex
theorem art_repeat_b86ef4391365 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 10)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1993/302#art:1~2: annex
theorem art_repeat_2e9fd19e9de7 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 85)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (19, 7), (21, 8), (23, 9), (25, 10), (27, 11), (29, 12), (31, 13), (33, 14), (35, 15), (37, 16), (39, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1993/306#art:1~2: annex (+ 18 more)
theorem art_repeat_ed0f7f612688 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1993/328#art:1~2: annex
theorem art_repeat_c0e30bfe8731 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 44)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1993/570#art:1~2: annex
theorem art_repeat_7e3e8fb47b74 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 8)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1993/99#art:1~2: annex (+ 1 more)
theorem art_repeat_26bed328377e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/124#art:1~2: annex (+ 1 more)
theorem art_repeat_96383ec4b6cc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 42)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/157#art:1~2: annex
theorem art_repeat_e7e4c5e0ad48 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 20)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (19, 6), (21, 7), (23, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/567#art:1~2: annex
theorem art_repeat_242fe429ed79 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 39)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/578#art:1~2: annex (+ 13 more)
theorem art_repeat_18c1424c9ea6 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/636#art:1~2: annex
theorem art_repeat_2c5a6b52b6be : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 7)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/64#art:1~2: annex
theorem art_repeat_ae442390881d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 45)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/641#art:1~2: annex
theorem art_repeat_7b5fbf0f1fa3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 63)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/672#art:1~2: annex
theorem art_repeat_e301b06430c3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 126)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#art:1~2: annex
theorem art_repeat_b65713517227 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 177)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/689#art:1~2: annex
theorem art_repeat_aa27cdf6b776 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 320)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (20, 8), (22, 9), (24, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/129#art:1~2: annex
theorem art_repeat_39a12ab1a067 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 34)]
    [(0, 1), (1, 1), (3, 2), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/17#art:1~2: annex
theorem art_repeat_f8067bccf667 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4)]
    [(0, 1), (1, 1), (3, 2), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/210#art:1~2: annex
theorem art_repeat_6b9315032194 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 21)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/304#art:1~2: annex (+ 3 more)
theorem art_repeat_33c75f89d5ed : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 32)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/308#art:1~2: annex
theorem art_repeat_b30e3ee0644e : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 56)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (15, 5), (16, 5), (18, 6), (19, 6), (21, 7), (22, 7), (24, 8), (25, 8), (27, 9), (28, 9), (30, 10), (31, 10), (33, 11), (34, 11), (36, 12), (37, 12), (39, 13), (40, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/479#art:1~2: annex
theorem art_repeat_b36b014db14f : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 34)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (19, 6), (20, 6), (22, 7), (23, 7), (25, 8), (26, 8), (28, 9), (29, 9), (31, 10), (33, 11), (35, 12), (37, 13), (39, 14), (41, 15), (43, 16), (45, 17), (47, 18), (49, 19)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/54#art:1~2: annex
theorem art_repeat_e07b23579eee : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 27)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/575#art:1~2: annex
theorem art_repeat_ca6fcdfcffbe : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 42)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (18, 4), (19, 4), (20, 4), (21, 4), (23, 5), (24, 5), (25, 5), (26, 5), (28, 6), (29, 6), (30, 6), (31, 6), (33, 7), (34, 7), (35, 7), (36, 7), (38, 8), (39, 8), (40, 8), (42, 9), (44, 10), (46, 11), (48, 12), (50, 13), (52, 14), (54, 15), (56, 16), (58, 17), (60, 18), (62, 19), (64, 20), (66, 21), (68, 22), (70, 23), (72, 24), (74, 25), (76, 26), (78, 27), (80, 28), (82, 29), (84, 30)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1996/164#art:1~2: annex
theorem art_repeat_29ec4853176d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 112)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1996/61#art:1~2: annex
theorem art_repeat_b05b072c75dd : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 58)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (15, 5), (16, 5), (18, 6), (19, 6), (21, 7), (23, 8), (25, 9), (27, 10), (29, 11), (31, 12), (33, 13), (35, 14), (37, 15), (39, 16), (41, 17), (43, 18), (45, 19), (47, 20), (49, 21), (51, 22), (53, 23), (55, 24), (57, 25), (59, 26), (61, 27), (63, 28), (65, 29), (67, 30), (69, 31), (71, 32), (73, 33), (75, 34), (77, 35), (79, 36), (81, 37), (83, 38), (85, 39), (87, 40), (89, 41), (91, 42)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/111#art:1~2: annex
theorem art_repeat_34e69706b5d5 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 15)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8), (19, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/169#art:1~2: annex
theorem art_repeat_e33ac774f57e : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 15)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (18, 6), (20, 7), (22, 8), (24, 9), (26, 10), (28, 11), (30, 12)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/170#art:1~2: annex (+ 2 more)
theorem art_repeat_76322062cbea : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 40)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/177#art:1~2: annex
theorem art_repeat_a9b201e2a7fd : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/19#art:1~2: annex
theorem art_repeat_c7989f03c01e : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 79)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16), (36, 17), (38, 18), (40, 19), (42, 20), (44, 21)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/232#art:1~2: annex
theorem art_repeat_dff5987fe1ef : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 105)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/301#art:1~2: annex (+ 10 more)
theorem art_repeat_9934aa03a25f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 31)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/31#art:1~2: annex
theorem art_repeat_27c7f690496b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 85)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/310#art:1~2: annex (+ 2 more)
theorem art_repeat_f4ced3d7a023 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 65)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/35#art:1~2: annex (+ 1 more)
theorem art_repeat_4d4b6e006841 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 96)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/359#art:1~2: annex
theorem art_repeat_4953da4eda8c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 68)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/407#art:1~2: annex (+ 1 more)
theorem art_repeat_a033c18143c1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 37)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/415#art:1~2: annex
theorem art_repeat_a4e53e4ea120 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 50)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16), (36, 17), (38, 18), (40, 19), (42, 20), (44, 21), (46, 22)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/63#art:1~2: annex
theorem art_repeat_f9242ce5ac63 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 100)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/64#art:1~2: annex
theorem art_repeat_b659601a23fe : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 109)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/65#art:1~2: annex (+ 1 more)
theorem art_repeat_3ca58093b6c0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 109)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/66#art:1~2: annex
theorem art_repeat_797599a78827 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 132)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/71#art:1~2: annex (+ 1 more)
theorem art_repeat_9cf067899ca3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 130)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/80#art:1~2: annex
theorem art_repeat_e8ed3dcbe130 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 131)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/83#art:1~2: annex
theorem art_repeat_28bdea7c10e3 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 106)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/84#art:1~2: annex
theorem art_repeat_9fab09609fc1 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 99)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/10#art:1~2: annex (+ 1 more)
theorem art_repeat_8fdec939b06f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/108#art:1~2: annex
theorem art_repeat_fcc872e55e32 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 132)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/110#art:1~2: annex
theorem art_repeat_43884462828b : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 42)]
    [(0, 1), (1, 1), (3, 2), (5, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/149#art:1~2: annex (+ 1 more)
theorem art_repeat_bdb2c15ff039 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 102)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/209#art:1~2: annex
theorem art_repeat_b102a26f285f : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 15)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/290#art:1~2: annex
theorem art_repeat_9cd94c4c18e8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3)]
    [(0, 1), (1, 1), (3, 2), (4, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/476#art:1~2: annex
theorem art_repeat_da489a48d18f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 48)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/498#art:1~2: annex (+ 1 more)
theorem art_repeat_03adb27f2351 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 50)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1998/93#art:1~2: annex
theorem art_repeat_cf9bcfaf3c9f : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 47)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (19, 7), (21, 8), (22, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/106#art:1~2: annex
theorem art_repeat_92eb757e6b8c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/107#art:1~2: annex
theorem art_repeat_26a52db90c5a : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 15)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/130#art:7~2: suffix or variant
theorem art_repeat_3eeeb0645281 : RepeatDefect [(1, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7), (7, 7)]
    [(6, 7), (7, 7), (8, 7), (9, 7), (10, 7), (11, 7), (12, 7), (13, 7), (14, 7), (15, 7), (16, 7), (17, 7), (18, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/167#art:1~2: annex (+ 1 more)
theorem art_repeat_3190cf1e21e3 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 45)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/198#art:1~2: annex
theorem art_repeat_2bed5642af52 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 8)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/232#art:1~2: annex (+ 1 more)
theorem art_repeat_7be7e4df3841 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 128)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/403#art:1~2: annex (+ 4 more)
theorem art_repeat_023078e9a15e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/422#art:1~2: annex
theorem art_repeat_55b661d82593 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 27)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8), (19, 9), (21, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/59#art:1~2: annex
theorem art_repeat_14b4046c26d9 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 9), (9, 55)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (17, 6), (18, 6), (20, 7), (21, 7), (23, 8), (25, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2000/232#art:1~2: annex (+ 2 more)
theorem art_repeat_e989df68e792 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 60)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2000/300#art:1~2: annex
theorem art_repeat_209172404a08 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 16)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (19, 7), (21, 8), (22, 8), (24, 9), (25, 9), (27, 10), (28, 10), (30, 11), (31, 11), (33, 12), (34, 12), (36, 13), (38, 14), (40, 15), (42, 16)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2000/348#art:1~2: annex (+ 1 more)
theorem art_repeat_6c0df439962e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 58)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2001/20#art:1~2: annex
theorem art_repeat_a4577b9f4bc3 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 9), (9, 10)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (19, 6), (20, 6), (22, 7), (23, 7), (25, 8), (27, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2002/102#art:1~2: annex
theorem art_repeat_f4b1befca068 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 64)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/148#art:1~2: annex
theorem art_repeat_a6edb70d9a38 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 60)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/243#art:1~2: annex
theorem art_repeat_3fc9454dd10b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 65)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/251#art:1~2: annex
theorem art_repeat_4d9d6452dbb7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 39)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/323#art:1~2: annex (+ 1 more)
theorem art_repeat_0458d098aeeb : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 101)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/332#art:1~2: annex
theorem art_repeat_efd081cdd980 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/34#art:1~2: annex
theorem art_repeat_8889b4b0e4a5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 24)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/382#art:1~2: annex
theorem art_repeat_2da249a0e767 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 92)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2003/76#art:1~2: annex
theorem art_repeat_98f06c1f9698 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 14)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2004/101#art:1~2: annex (+ 1 more)
theorem art_repeat_66cbbc325faa : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2004/12#art:1~2: annex
theorem art_repeat_7e2cadafd333 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 57)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2004/187#art:1~2: annex
theorem art_repeat_7c298abadef4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 110)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2004/201#art:1~2: annex
theorem art_repeat_847d2ad7bc99 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 75)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2004/212#art:1~2: annex
theorem art_repeat_3f54a53c3367 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 74), (76, 77)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2004/324#art:1~2: annex
theorem art_repeat_80185800f2f1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 93)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2005/130#art:1~2: annex
theorem art_repeat_ca287a01ddae : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 31)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2005/23#art:1~2: annex
theorem art_repeat_38020c0b4b85 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 55)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2005/257#art:1~2: annex
theorem art_repeat_c83e8ba8c758 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2005/277#art:1~2: annex
theorem art_repeat_d141e05792bf : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 76)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2005/282#art:1~2: annex
theorem art_repeat_4164707b92b5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 44)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2006/115#art:1~2: annex (+ 3 more)
theorem art_repeat_50a800ef5f8c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 11)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2006/146#art:1~2: annex
theorem art_repeat_e0523d7548a7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 41)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2006/16#art:1~2: annex
theorem art_repeat_24c9fb107895 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 59), (59, 60), (60, 61), (61, 61)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (15, 5), (16, 5), (18, 6), (19, 6), (21, 7), (23, 8), (25, 9), (27, 10), (29, 11), (31, 12), (33, 13), (35, 14), (37, 15), (39, 16), (41, 17), (43, 18), (45, 19), (47, 20), (49, 21), (51, 22), (53, 23), (55, 24), (57, 25), (59, 26), (61, 27), (63, 28), (65, 29), (67, 30), (69, 31), (71, 32), (73, 33), (75, 34), (77, 35), (79, 36), (81, 37), (83, 38), (85, 39), (87, 40), (89, 41), (91, 42), (93, 43), (95, 44), (97, 45), (99, 46), (101, 47), (103, 48), (105, 49), (107, 50), (109, 51), (111, 52), (113, 53), (115, 54), (117, 55), (119, 56), (121, 57), (123, 58), (125, 59), (127, 60), (129, 61)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2007/19#art:1~2: annex
theorem art_repeat_500732ee250b : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 35)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2008/217#art:1~2: annex
theorem art_repeat_911b19d15f61 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 35)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2008/71#art:1~2: annex
theorem art_repeat_e1f858ccdac5 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 40)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2008/73#art:1~2: annex (+ 1 more)
theorem art_repeat_22bd13c678a8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 33)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2009/116#art:1~2: annex
theorem art_repeat_131210e02f2d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 71)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2009/20#art:1~2: annex
theorem art_repeat_fc650242f2db : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 29)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2009/7#art:1~2: annex
theorem art_repeat_b699e22b97e8 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 23)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2010/118#art:1~2: annex
theorem art_repeat_e4077baf6063 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 31)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2010/151#art:1~2: annex
theorem art_repeat_d1dea45f9def : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 139)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2010/84#art:1~2: annex
theorem art_repeat_b25cf5a5ff41 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 47)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2010/97#art:1~2: annex
theorem art_repeat_77cdd60916f7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 135)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2011/154#art:1~2: annex
theorem art_repeat_584244606f8d : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 250)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2011/205#art:1~2: annex (+ 6 more)
theorem art_repeat_061e7a9d884b : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 30)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/126#art:1~2: annex (+ 1 more)
theorem art_repeat_b3fd35f375c9 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/127#art:1~2: annex
theorem art_repeat_b51b99131617 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/128#art:1~2: annex
theorem art_repeat_ceeb9cedf7f0 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24), (48, 25), (50, 26), (52, 27), (54, 28), (56, 29), (58, 30), (60, 31), (62, 32)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/165#art:1~2: annex
theorem art_repeat_26a2f69a194c : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 37)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (11, 5), (13, 6), (15, 7), (17, 8), (19, 9), (21, 10), (23, 11), (25, 12), (27, 13), (29, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/17#art:1~2: annex
theorem art_repeat_16ce1937b1bd : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 55)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (15, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/172#art:1~2: annex
theorem art_repeat_72e89d8bb831 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 50)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/240#art:1~2: annex
theorem art_repeat_84732f62039c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 53)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/3#art:14~2: suffix or variant
theorem art_repeat_861be5745f5e : RepeatDefect [(1, 14), (14, 14), (14, 14), (14, 14), (14, 21)]
    [(13, 14), (14, 14), (15, 14), (16, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/90#art:1~2: annex
theorem art_repeat_0d1fb511ff00 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 15)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2013/14#art:1~2: annex
theorem art_repeat_8262f6886097 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 23)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16), (36, 17), (38, 18), (40, 19), (42, 20), (44, 21), (46, 22), (48, 23)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2013/77#art:1~2: annex
theorem art_repeat_00a311ea8858 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 81)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2014/174#art:1~2: annex
theorem art_repeat_6091de722a41 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 45)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (6, 2), (7, 2), (8, 2), (9, 2), (10, 2), (12, 3), (13, 3), (14, 3), (15, 3), (16, 3), (18, 4), (19, 4), (20, 4), (21, 4), (22, 4), (24, 5), (25, 5), (26, 5), (27, 5), (29, 6), (30, 6), (31, 6), (32, 6), (34, 7), (35, 7), (36, 7), (38, 8), (39, 8), (41, 9), (42, 9), (44, 10), (45, 10), (47, 11), (48, 11), (50, 12), (51, 12), (53, 13), (54, 13), (56, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2014/71#art:1~2: annex
theorem art_repeat_b28ff6b19bcf : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 28)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2015/101#art:1~2: annex
theorem art_repeat_079f51381c3f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 63)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2015/120#art:1~2: annex
theorem art_repeat_d5c8044cf2ca : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 337)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2015/169#art:1~2: annex
theorem art_repeat_9372592c7330 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 486)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2015/35#art:1~2: annex
theorem art_repeat_df34edcc8743 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 40)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2015/93#art:1~2: annex
theorem art_repeat_979d11501a50 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 33)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2015/95#art:1~2: annex
theorem art_repeat_45c9075c17fe : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 12)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/110#art:1~2: annex
theorem art_repeat_f2138c5efaa7 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 60)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/139#art:1~2: annex
theorem art_repeat_cb4d0c4fb394 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 363)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/186#art:1~2: annex
theorem art_repeat_ed078e59eaa3 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30), (30, 31), (31, 32), (32, 33), (33, 34), (34, 35), (35, 36), (36, 37), (37, 38), (38, 39), (39, 40), (40, 41), (41, 42), (42, 43), (43, 44), (44, 45), (45, 46), (46, 47), (47, 48), (48, 49), (49, 50), (50, 51), (51, 52), (52, 53), (53, 54), (54, 55), (55, 56), (56, 57), (57, 58), (58, 124)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17), (39, 18), (41, 19), (43, 20), (45, 21), (47, 22), (49, 23), (51, 24), (53, 25), (55, 26), (57, 27), (59, 28), (61, 29), (63, 30), (65, 31), (67, 32), (69, 33), (71, 34), (73, 35), (75, 36), (77, 37), (79, 38), (81, 39), (83, 40), (85, 41), (87, 42), (89, 43), (91, 44), (93, 45), (95, 46), (97, 47), (99, 48), (101, 49), (103, 50), (105, 51), (107, 52), (109, 53), (111, 54), (113, 55), (115, 56), (117, 57), (119, 58)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/210#art:1~2: annex (+ 1 more)
theorem art_repeat_34ecbc4eb1d6 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 13)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/214#art:1~2: annex
theorem art_repeat_743f1a40fc34 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 89)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/249#art:1~2: annex (+ 6 more)
theorem art_repeat_34b910125584 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 13)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/79#art:1~2: annex
theorem art_repeat_969b33b3aa83 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 25)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (15, 5), (17, 6), (18, 6), (20, 7), (21, 7), (23, 8), (24, 8), (26, 9), (28, 10), (30, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2017/1#art:1~2: annex
theorem art_repeat_79093faa150e : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 7)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (11, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2017/12#art:2~2: annex
theorem art_repeat_5c892caf59d9 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 11)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2017/151#art:1~2: annex
theorem art_repeat_72a00d42b9c4 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25), (25, 26), (26, 27), (27, 28), (28, 29), (29, 30)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2), (10, 3), (11, 3), (12, 3), (13, 3), (15, 4), (16, 4), (17, 4), (18, 4), (20, 5), (21, 5), (22, 5), (24, 6), (25, 6), (26, 6), (28, 7), (29, 7), (31, 8), (32, 8), (34, 9), (35, 9), (37, 10), (39, 11), (41, 12), (43, 13), (45, 14), (47, 15), (49, 16), (51, 17), (53, 18), (55, 19), (57, 20), (59, 21), (61, 22), (63, 23), (65, 24), (67, 25), (69, 26), (71, 27), (73, 28), (75, 29)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2017/164#art:1~2: annex
theorem art_repeat_e3c154a0bed3 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 7), (7, 8), (8, 8), (8, 8), (8, 9), (9, 9), (9, 9), (9, 10), (10, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 14), (14, 20)]
    [(0, 1), (1, 1), (2, 1), (3, 1), (5, 2), (6, 2), (7, 2), (8, 2), (10, 3), (11, 3), (12, 3), (13, 3), (15, 4), (16, 4), (17, 4), (18, 4), (20, 5), (21, 5), (22, 5), (24, 6), (25, 6), (26, 6), (28, 7), (29, 7), (30, 7), (32, 8), (33, 8), (34, 8), (36, 9), (37, 9), (38, 9), (40, 10), (41, 10), (42, 10), (44, 11), (45, 11), (47, 12), (48, 12), (50, 13), (52, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2017/185#art:1~2: annex (+ 1 more)
theorem art_repeat_53ab6706496c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2017/196#art:1~2: annex
theorem art_repeat_3f3f7aa2a0b7 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 34)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/113#art:1~2: annex (+ 1 more)
theorem art_repeat_75f8e27228a1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/120#art:1~2: annex
theorem art_repeat_0d24c7e3c9b6 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 11)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/146#art:1~2: annex
theorem art_repeat_90b2a6e8c08e : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 25)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10), (24, 11), (26, 12), (28, 13), (30, 14), (32, 15), (34, 16), (36, 17), (38, 18), (40, 19), (42, 20), (44, 21), (46, 22), (48, 23), (50, 24)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/149#art:1~2: annex
theorem art_repeat_a7a40efb7bc1 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 11)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (19, 6), (20, 6), (22, 7), (23, 7), (25, 8), (26, 8), (28, 9), (29, 9), (31, 10), (32, 10), (34, 11), (35, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/39#art:1~2: annex
theorem art_repeat_7d2b57e06549 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 41)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/42#art:1~2: annex
theorem art_repeat_b9e08f601066 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 89)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/5#art:1~2: annex
theorem art_repeat_856bbde01f26 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2019/88#art:1~2: annex
theorem art_repeat_c9dff6be2b21 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 35)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (18, 5), (20, 6), (21, 6), (22, 6), (24, 7), (25, 7), (27, 8), (28, 8), (30, 9), (31, 9), (33, 10), (34, 10), (36, 11), (37, 11), (39, 12), (40, 12), (42, 13), (43, 13), (45, 14), (46, 14), (48, 15), (49, 15), (51, 16), (53, 17), (55, 18), (57, 19)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2020/115#art:1~2: annex
theorem art_repeat_92beaee70deb : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 3), (3, 4), (4, 4), (4, 4), (4, 5), (5, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 10), (10, 11), (11, 20)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (10, 3), (12, 4), (13, 4), (14, 4), (16, 5), (17, 5), (18, 5), (20, 6), (21, 6), (23, 7), (24, 7), (26, 8), (27, 8), (29, 9), (31, 10), (33, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2020/143#art:1~2: annex (+ 1 more)
theorem art_repeat_055acaca20cc : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 17)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2020/145#art:1~2: annex (+ 1 more)
theorem art_repeat_33f67ddb6f26 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 60)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2020/82#art:1~2: annex
theorem art_repeat_0c5b86b96cf1 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 15), (17, 20)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2020/93#art:1~2: annex
theorem art_repeat_ecb5d5a2c7a0 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 32)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2021/240#art:1~2: annex (+ 1 more)
theorem art_repeat_09bef0157f18 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2021/49#art:1~2: annex
theorem art_repeat_922f0e42ced2 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 9)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2021/60#art:1~2: annex
theorem art_repeat_3f781f8249cd : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 40)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2022/116#art:1~2: annex
theorem art_repeat_74dd8f3e601c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 51)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2022/45#art:1~2: annex
theorem art_repeat_d84ac7d62d65 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 30)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (17, 7), (19, 8), (21, 9), (23, 10), (25, 11), (27, 12), (29, 13), (31, 14), (33, 15), (35, 16), (37, 17), (39, 18), (41, 19), (43, 20), (45, 21), (47, 22)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2022/93#art:1~2: annex
theorem art_repeat_05594460808f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 30)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2023/55#art:1~2: annex
theorem art_repeat_3766e4daea99 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2023/83#art:1~2: annex
theorem art_repeat_461130268c5f : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 15)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2024/14#art:1~2: annex
theorem art_repeat_43846ba58356 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 14)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2024/184#art:1~2: annex
theorem art_repeat_a8391feb1292 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 67)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2024/54#art:1~2: annex
theorem art_repeat_bcc213fdb84e : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 26)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto-legge/1919/2205#art:1~2: annex
theorem art_repeat_931d70f47689 : RepeatDefect [(1, 1), (1, 2), (2, 72)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1873/1687#art:1~2: annex
theorem art_repeat_5055b9287077 : RepeatDefect [(1, 1), (1, 2), (2, 65)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1890/7045#art:1~2: annex
theorem art_repeat_40b887eac01f : RepeatDefect [(1, 1), (1, 168)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1896/592#art:1~2: annex
theorem art_repeat_7e48f4d5d125 : RepeatDefect [(1, 1), (1, 2), (2, 128)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1897/178#art:1~2: annex
theorem art_repeat_05b1ba6499db : RepeatDefect [(1, 1), (1, 83)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1901/45#art:1~2: annex
theorem art_repeat_f6d3ed7b5763 : RepeatDefect [(1, 1), (1, 194)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1902/226#art:1~2: annex
theorem art_repeat_373a7afa8f00 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 89)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1904/368#art:1~2: annex
theorem art_repeat_c48f25ac4415 : RepeatDefect [(1, 1), (1, 170)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1904/713#art:1~2: annex
theorem art_repeat_e939d2fdad16 : RepeatDefect [(1, 1), (1, 174)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1905/152#art:1~2: annex (+ 2 more)
theorem art_repeat_1c80b974e81a : RepeatDefect [(1, 1), (1, 87)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1906/37#art:1~2: annex
theorem art_repeat_3a6eac0aa110 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (11, 4), (13, 5), (14, 5), (16, 6), (17, 6), (19, 7), (20, 7), (22, 8), (23, 8), (25, 9), (26, 9), (28, 10), (29, 10), (31, 11), (32, 11), (34, 12), (35, 12), (37, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1907/641#art:1~2: annex (+ 1 more)
theorem art_repeat_a064c49452d0 : RepeatDefect [(1, 1), (1, 57)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1907/642#art:1~2: annex (+ 1 more)
theorem art_repeat_ab550832f462 : RepeatDefect [(1, 1), (1, 97)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1907/643#art:1~2: annex (+ 1 more)
theorem art_repeat_cd3f440b3548 : RepeatDefect [(1, 1), (1, 77)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1907/667#art:1~2: annex
theorem art_repeat_976b7d2663e8 : RepeatDefect [(1, 1), (1, 2), (2, 144)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1908/ccccxvii#art:1~2: annex (+ 2 more)
theorem art_repeat_dbbf4e2420af : RepeatDefect [(1, 1), (1, 49)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1909/242#art:1~2: annex
theorem art_repeat_4e53f4f2aaeb : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 164)]
    [(0, 1), (2, 2), (4, 3), (6, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1909/454#art:1~2: annex (+ 1 more)
theorem art_repeat_f192c0f7fbbc : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 75)]
    [(0, 1), (1, 1), (3, 2), (5, 3), (7, 4), (9, 5), (11, 6), (13, 7), (15, 8), (17, 9), (19, 10), (21, 11), (23, 12), (25, 13), (27, 14), (29, 15), (31, 16), (33, 17), (35, 18), (37, 19), (39, 20), (41, 21), (43, 22), (45, 23), (47, 24)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1909/612-009u0612#art:1~2: annex
theorem art_repeat_2e9ecbef313c : RepeatDefect [(1, 1), (1, 115)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1909/666#art:1~2: annex (+ 1 more)
theorem art_repeat_8565fca61b75 : RepeatDefect [(1, 1), (1, 91)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1909/762#art:1~2: annex (+ 1 more)
theorem art_repeat_d5f4b37c5abd : RepeatDefect [(1, 1), (1, 161)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1910/472#art:1~2: annex (+ 1 more)
theorem art_repeat_4baf6482b44b : RepeatDefect [(1, 1), (1, 95)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1911/1163#art:1~2: annex (+ 1 more)
theorem art_repeat_0d598cfe18bc : RepeatDefect [(1, 1), (1, 126)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1911/297#art:1~2: annex (+ 1 more)
theorem art_repeat_f0056ff6a5f6 : RepeatDefect [(1, 1), (1, 239)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1913/1068#art:1~2: annex
theorem art_repeat_3919319fce5b : RepeatDefect [(1, 1), (1, 108)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1914/1326#art:1~2: annex
theorem art_repeat_8e68007c8395 : RepeatDefect [(1, 1), (1, 306)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1914/1486#art:1~2: annex
theorem art_repeat_57f1dbe506a4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 37)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1920/1285#art:1~2: annex (+ 1 more)
theorem art_repeat_4137c95acb79 : RepeatDefect [(1, 1), (1, 90)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1923/1021-023u1021#art:1~2: annex
theorem art_repeat_b25211dcce41 : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 15)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (7, 3), (8, 3), (10, 4), (11, 4), (13, 5), (14, 5), (16, 6), (17, 6), (19, 7), (20, 7), (22, 8), (23, 8), (25, 9), (26, 9), (28, 10), (29, 10), (31, 11), (32, 11), (34, 12), (36, 13), (38, 14), (40, 15)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1923/1189#art:1~2: annex
theorem art_repeat_6921736f2dd8 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (14, 6), (16, 7), (18, 8), (20, 9), (22, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1923/560#art:1~2: annex
theorem art_repeat_c487416a4d4a : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 18)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1924/1422#art:1~2: annex
theorem art_repeat_b5af706a22db : RepeatDefect [(1, 1), (1, 154)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1924/1590#art:1~2: annex (+ 1 more)
theorem art_repeat_7b24969128f4 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 120)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1924/674#art:1~2: annex
theorem art_repeat_8bfbc070c9c7 : RepeatDefect [(1, 1), (1, 2), (2, 143)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1925/230#art:1~2: annex (+ 1 more)
theorem art_repeat_1e2246c12125 : RepeatDefect [(1, 1), (1, 78)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1925/2537#art:1~2: annex (+ 1 more)
theorem art_repeat_287d62a4f2da : RepeatDefect [(1, 1), (1, 74)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/1126-026u1126#art:1~2: annex
theorem art_repeat_55eea4d16e1e : RepeatDefect [(1, 1), (1, 193)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/126#art:1~2: annex
theorem art_repeat_a89e55dff2ee : RepeatDefect [(1, 1), (1, 2), (2, 224)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/1361#art:1~2: annex
theorem art_repeat_042fd10b3391 : RepeatDefect [(1, 1), (1, 135)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/1683#art:1~2: annex
theorem art_repeat_20c0735a76ba : RepeatDefect [(1, 1), (1, 2), (2, 112)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/2481#art:1~2: annex
theorem art_repeat_322c6d37e8d5 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 42)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/718#art:1~2: annex
theorem art_repeat_914149436f85 : RepeatDefect [(1, 1), (1, 238)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1926/778#art:1~2: annex
theorem art_repeat_653f9443449f : RepeatDefect [(1, 1), (1, 2), (2, 39)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1927/147#art:1~2: annex
theorem art_repeat_d5a698c4bbd8 : RepeatDefect [(1, 1), (1, 69)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1927/2801#art:1~2: annex (+ 1 more)
theorem art_repeat_78c5c82011f0 : RepeatDefect [(1, 1), (1, 72)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1927/2822#art:1~2: annex
theorem art_repeat_f76ecf8f102e : RepeatDefect [(1, 1), (1, 41)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1927/824#art:1~2: annex
theorem art_repeat_8d456672f2a4 : RepeatDefect [(1, 1), (1, 114)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1928/1024#art:1~2: annex (+ 1 more)
theorem art_repeat_6ae1498c8281 : RepeatDefect [(1, 1), (1, 36)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1928/1369-028u1369#art:1~2: annex
theorem art_repeat_a0b26e39f931 : RepeatDefect [(1, 1), (1, 164)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1928/3298#art:1~2: annex (+ 1 more)
theorem art_repeat_47823b54a8f8 : RepeatDefect [(1, 1), (1, 63)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1928/332#art:1~2: annex
theorem art_repeat_7a56d0e0a1cb : RepeatDefect [(1, 1), (1, 85)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1929/1997-029u1997#art:1~2: annex
theorem art_repeat_3d0e511ae445 : RepeatDefect [(1, 1), (1, 162)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1929/2262#art:1~2: annex
theorem art_repeat_ac93333b8e49 : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 84)]
    [(0, 1), (2, 2), (4, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1929/499#art:1~2: annex
theorem art_repeat_0381a540365c : RepeatDefect [(1, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 22), (22, 23), (23, 24), (24, 138)]
    [(0, 1), (2, 2), (4, 3), (6, 4), (8, 5), (10, 6), (12, 7), (14, 8), (16, 9), (18, 10), (20, 11), (22, 12), (24, 13), (26, 14), (28, 15), (30, 16), (32, 17), (34, 18), (36, 19), (38, 20), (40, 21), (42, 22), (44, 23), (46, 24)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1929/519#art:1~2: annex
theorem art_repeat_7b1b5af69941 : RepeatDefect [(1, 1), (1, 84)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1930/1182#art:1~2: annex
theorem art_repeat_016a3ac37abb : RepeatDefect [(1, 1), (1, 1), (1, 1), (1, 2), (2, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (10, 11), (11, 12), (12, 13), (13, 14), (14, 15), (15, 16), (16, 17), (17, 18), (18, 18)]
    [(0, 1), (1, 1), (2, 1), (4, 2), (5, 2), (6, 2), (8, 3), (9, 3), (11, 4), (12, 4), (14, 5), (16, 6), (18, 7), (20, 8), (22, 9), (24, 10), (26, 11), (28, 12), (30, 13), (32, 14), (34, 15), (36, 16), (38, 17), (40, 18)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1930/1398#art:500-999/art:518~2: suffix or variant (+ 1 more)
theorem art_repeat_3cf7d7fbf69d : RepeatDefect [(500, 518), (518, 518), (518, 518), (518, 518), (518, 518), (518, 518), (518, 518), (518, 518), (518, 518), (518, 609), (609, 609), (609, 734)]
    [(18, 518), (19, 518), (20, 518), (21, 518), (22, 518), (23, 518), (24, 518), (25, 518), (26, 518), (118, 609), (119, 609)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1931/148#art:1~2: annex
theorem art_repeat_701e7b15e145 : RepeatDefect [(1, 1), (1, 1), (1, 2), (2, 2), (2, 3), (3, 3), (3, 4), (4, 4), (4, 5), (5, 5), (5, 6), (6, 6), (6, 7), (7, 7), (7, 8), (8, 8), (8, 9), (9, 9), (9, 10), (10, 10), (10, 11), (11, 11), (11, 12), (12, 12), (12, 13), (13, 13), (13, 14), (14, 14), (14, 15), (15, 15), (15, 16), (16, 17), (17, 18), (18, 19), (19, 20), (20, 21), (21, 59)]
    [(0, 1), (1, 1), (3, 2), (4, 2), (6, 3), (7, 3), (9, 4), (10, 4), (12, 5), (13, 5), (15, 6), (16, 6), (18, 7), (19, 7), (21, 8), (22, 8), (24, 9), (25, 9), (27, 10), (28, 10), (30, 11), (31, 11), (33, 12), (34, 12), (36, 13), (37, 13), (39, 14), (40, 14), (42, 15), (43, 15), (45, 16), (47, 17), (49, 18), (51, 19), (53, 20), (55, 21)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1931/1604#art:1~2: annex (+ 1 more)
theorem art_repeat_241172686296 : RepeatDefect [(1, 1), (1, 93)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1933/1364#art:1~2: annex (+ 1 more)
theorem art_repeat_a941b05397a1 : RepeatDefect [(1, 1), (1, 107)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1933/1669#art:1~2: annex
theorem art_repeat_5a125ee3047d : RepeatDefect [(1, 1), (1, 2), (2, 107)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1933/215#art:1~2: annex
theorem art_repeat_e307b4ddd544 : RepeatDefect [(1, 1), (1, 121)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1936/645#art:1~2: annex (+ 1 more)
theorem art_repeat_54e974d611d8 : RepeatDefect [(1, 1), (1, 344)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1938/1269#art:1~2: annex
theorem art_repeat_94e65abb2a7e : RepeatDefect [(1, 1), (1, 2), (2, 121)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1938/2153#art:1~2: annex
theorem art_repeat_b7cbd17ff403 : RepeatDefect [(1, 1), (1, 2), (2, 141)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1939/1898#art:1~2: annex
theorem art_repeat_c3c265a7eb7e : RepeatDefect [(1, 1), (1, 2), (2, 138)]
    [(0, 1), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1940/1045#art:1~2: annex
theorem art_repeat_e233cf29c80d : RepeatDefect [(1, 1), (1, 56)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1940/1443#codice:di/art:500-999/art:669~2: suffix or variant (+ 1 more)
theorem art_repeat_a98eab3e0837 : RepeatDefect [(500, 669), (669, 669), (669, 669), (669, 669), (669, 840), (840, 840), (840, 840), (840, 840), (840, 840), (840, 840), (840, 840)]
    [(169, 669), (170, 669), (171, 669), (172, 669), (344, 840), (345, 840), (346, 840), (347, 840), (348, 840), (349, 840)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1941/1022#art:1~2: annex
theorem art_repeat_65dcb01e050e : RepeatDefect [(1, 1), (1, 92)]
    [(0, 1)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1942/262#art:2000-2499/art:2396~2: suffix or variant
theorem art_repeat_58ba16b654b7 : RepeatDefect [(2000, 2396), (2396, 2396), (2396, 2396), (2396, 2409), (2409, 2409), (2409, 2409), (2409, 2409), (2409, 2409), (2409, 2409), (2409, 2409), (2409, 2409), (2409, 2409), (2409, 2499)]
    [(396, 2396), (397, 2396), (398, 2396), (412, 2409), (413, 2409), (414, 2409), (415, 2409), (416, 2409), (417, 2409), (418, 2409), (419, 2409), (420, 2409)] := repeatDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1942/262#art:2500-2999/art:2545~2: suffix or variant
theorem art_repeat_ed7ef4acd27c : RepeatDefect [(2500, 2545), (2545, 2545), (2545, 2545), (2545, 2545), (2545, 2545), (2545, 2545), (2545, 2545), (2545, 2545), (2545, 2969)]
    [(45, 2545), (46, 2545), (47, 2545), (48, 2545), (49, 2545), (50, 2545), (51, 2545), (52, 2545)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2009/135#art:15: amending text
theorem par_jump_1373d0cbff73 : JumpDefect [(3, 4), (9, 9)]
    [(1, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1987/585#art:1: amending text
theorem par_jump_fad30db158ab : JumpDefect [(8, 8), (19, 19)]
    [(0, 8, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2001/345#art:2: repealed or reserved item
theorem par_jump_82df5ff6b879 : JumpDefect [(2, 5), (7, 10), (12, 12)]
    [(3, 5, 7), (7, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2013/31#art:8: amending text
theorem par_jump_609595df7c26 : JumpDefect [(5, 6), (11, 12)]
    [(1, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1931/1175#art:1~2: annex, suffix or variant
theorem art_repeat_6e575ecb5e68 : RepeatDefect [(1, 1), (1, 110), (110, 110), (110, 344)]
    [(0, 1), (110, 110), (111, 110)] := repeatDefect _ _ (by decide +kernel)

/-! ## Dates that do not exist, without a linked error record (5)

The date is printed as stated and is not in the calendar. No error is claimed here: the slip may be in the held copy,
or the text quotes the date to correct it. The provisions are not named. -/
theorem date_1983_11_31 : NoSuchDate 1983 11 31 30 := noSuchDate (by decide)
theorem date_1989_11_31 : NoSuchDate 1989 11 31 30 := noSuchDate (by decide)
theorem date_1981_6_31 : NoSuchDate 1981 6 31 30 := noSuchDate (by decide)
theorem date_1986_2_29 : NoSuchDate 1986 2 29 28 := noSuchDate (by decide)
theorem date_2000_11_31 : NoSuchDate 2000 11 31 30 := noSuchDate (by decide)

/-! ## Withdrawn: the list was read wrongly (715)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- normativa/decreto-legge/1993/331#art:57: two lists (+ 70 more, also read wrongly)
theorem par_repeat_d3365dd661cf : RepeatDefect [(2, 2), (2, 2)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/257#art:4: two lists
theorem par_repeat_f9f63735c252 : RepeatDefect [(1, 5), (5, 5)]
    [(4, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/168#art:4: two lists (+ 3 more, also read wrongly)
theorem par_repeat_a15cefa77369 : RepeatDefect [(2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/201#art:8: two lists (+ 3 more, also read wrongly)
theorem par_repeat_3b23f278c704 : RepeatDefect [(3, 3), (3, 3)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/93#art:1: outer and inner list (+ 7 more, also read wrongly)
theorem par_repeat_c55ed1907efc : RepeatDefect [(1, 4), (4, 4)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2013/32#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_ada8c8ce0a69 : RepeatDefect [(2, 8), (8, 8)]
    [(6, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2000/366#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_d2cf5b9c6590 : RepeatDefect [(3, 3), (3, 4)]
    [(0, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2002/95#art:1: two lists (+ 3 more, also read wrongly)
theorem par_repeat_096dbc166121 : RepeatDefect [(4, 4), (4, 4)]
    [(0, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2015/37#art:1: two lists
theorem par_repeat_fe76479c07a0 : RepeatDefect [(6, 6), (6, 6)]
    [(0, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1998/322#art:3: broken line
theorem par_repeat_2fb13d77023d : RepeatDefect [(190, 190), (190, 190)]
    [(0, 190)] := repeatDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p30306#text: outer and inner list
theorem par_jump_872c53bb9d1f : JumpDefect [(1, 3), (86, 112)]
    [(2, 3, 86)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p24320#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_4268504c1a58 : JumpDefect [(1, 3), (59, 60)]
    [(2, 3, 59)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p24320#text: outer and inner list
theorem par_jump_f4e4fceefc7a : JumpDefect [(1, 3), (61, 143)]
    [(2, 3, 61)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31627#text: outer and inner list
theorem par_jump_651d6a146c0f : JumpDefect [(1, 2), (12, 21)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31660#text: outer and inner list
theorem par_jump_4ce87c124e65 : JumpDefect [(1, 2), (14, 22)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31691#text: outer and inner list
theorem par_jump_e5bb5d5ff85d : JumpDefect [(1, 2), (8, 15)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31858#text: outer and inner list
theorem par_jump_549ef6500d70 : JumpDefect [(1, 2), (6, 16)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2011/70#art:3: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_cbd578eb87ee : JumpDefect [(2, 2), (8, 8)]
    [(0, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/1948/121#art:2: number in the line
theorem par_jump_9cdd47bccdca : JumpDefect [(1, 1), (5, 5), (7, 7)]
    [(0, 1, 5), (1, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_87dc8ed8f42e : JumpDefect [(1, 4), (23, 23)]
    [(3, 4, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_ec871e5d5546 : JumpDefect [(1, 1), (77, 77)]
    [(0, 1, 77)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_f0e35936ca27 : JumpDefect [(1, 1), (88, 88)]
    [(0, 1, 88)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_d15e3f7c77c5 : JumpDefect [(1, 3), (92, 92)]
    [(2, 3, 92)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/159#art:15: two lists
theorem par_jump_dd56bd506d5b : JumpDefect [(1, 1), (412, 412)]
    [(0, 1, 412)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2016/92#art:1: two lists
theorem par_jump_64a5e94b1250 : JumpDefect [(2, 2), (17, 18)]
    [(0, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/90#art:8: two lists
theorem par_jump_71986428b581 : JumpDefect [(1, 3), (151, 152)]
    [(2, 3, 151)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2024/46#art:1: two lists (+ 2 more, also read wrongly)
theorem par_jump_3ce24aa939e6 : JumpDefect [(1, 3), (18, 18)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#art:3: two lists
theorem par_jump_98ec36117297 : JumpDefect [(1, 2), (19, 19)]
    [(1, 2, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_1f8e41b351ee : JumpDefect [(1, 5), (8, 8)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_773dcb4f4b2c : JumpDefect [(1, 3), (11, 11)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_c8e14ddea573 : JumpDefect [(1, 3), (12, 12)]
    [(2, 3, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2015/39#art:1: two lists
theorem par_jump_0b324ebfb365 : JumpDefect [(1, 7), (19, 19)]
    [(6, 7, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dm/1991/232#art:89: number in the line
theorem par_jump_be3332398a36 : JumpDefect [(1, 2), (6, 6), (8, 8), (10, 13), (16, 16)]
    [(1, 2, 6), (2, 6, 8), (3, 8, 10), (7, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:1: two lists
theorem par_jump_6c6e45e6b04e : JumpDefect [(1, 4), (14, 14)]
    [(3, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1954/738#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_566a830694cb : JumpDefect [(4, 4), (14, 15)]
    [(0, 4, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1974/875#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_a1499010f89c : JumpDefect [(1, 16), (18, 19)]
    [(15, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1986/852#art:1: number in the line
theorem par_jump_22f99b962359 : JumpDefect [(1, 3), (6, 17)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1996/484#accordo-medici-medicina-generale-allegato:l: number in the line
theorem par_jump_afb57443c051 : JumpDefect [(1, 4), (6, 20)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1990/387#art:10: outer and inner list
theorem par_jump_88aa5addc2f5 : JumpDefect [(1, 2), (7, 14)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:1: two lists
theorem par_jump_bdf7d2f90819 : JumpDefect [(1, 4), (8, 8), (237, 237)]
    [(3, 4, 8), (4, 8, 237)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:2: two lists
theorem par_jump_32a781399d3f : JumpDefect [(1, 15), (62, 62)]
    [(14, 15, 62)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:11: two lists
theorem par_jump_8abc04455321 : JumpDefect [(2, 2), (100, 100)]
    [(0, 2, 100)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:11: two lists
theorem par_jump_1c39f60fd511 : JumpDefect [(1, 15), (103, 103)]
    [(14, 15, 103)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:11: two lists
theorem par_jump_fde3ad082313 : JumpDefect [(1, 4), (225, 225)]
    [(3, 4, 225)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:12: two lists
theorem par_jump_d9d02c25347e : JumpDefect [(1, 8), (93, 93)]
    [(7, 8, 93)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:12: two lists
theorem par_jump_7dc48b5714d7 : JumpDefect [(1, 12), (97, 97)]
    [(11, 12, 97)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:12: two lists
theorem par_jump_3e24f2e789f2 : JumpDefect [(1, 14), (96, 96)]
    [(13, 14, 96)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:30: two lists
theorem par_jump_7ad3da26384b : JumpDefect [(1, 8), (179, 179)]
    [(7, 8, 179)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:37: two lists
theorem par_jump_156fe407a88b : JumpDefect [(1, 3), (207, 207)]
    [(2, 3, 207)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:38: two lists
theorem par_jump_3397673d4d23 : JumpDefect [(1, 1), (21, 21), (203, 203)]
    [(0, 1, 21), (1, 21, 203)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p28331#text: outer and inner list
theorem par_repeat_8b8e02ff33ab : RepeatDefect [(1, 4), (4, 22)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1992/306#art:7: two lists (+ 11 more, also read wrongly)
theorem par_repeat_ead0aa0ca064 : RepeatDefect [(2, 2), (2, 6)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1994/330#art:1: two lists (+ 8 more, also read wrongly)
theorem par_repeat_e55a440b85b0 : RepeatDefect [(1, 2), (2, 5)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2006/223#art:37: two lists (+ 1 more, also read wrongly)
theorem par_repeat_6f6432cac810 : RepeatDefect [(1, 2), (2, 15)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2012/1#art:17: two lists
theorem par_repeat_6e1cedc0d33b : RepeatDefect [(13, 14), (14, 14)]
    [(1, 14)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2017/91#art:9bis: two lists (+ 3 more, also read wrongly)
theorem par_repeat_03eb8967c40b : RepeatDefect [(2, 2), (2, 2), (2, 5)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2000/103#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_79510ddd7eb6 : RepeatDefect [(2, 2), (2, 14)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2000/296#art:3: two lists (+ 1 more, also read wrongly)
theorem par_repeat_4be675660581 : RepeatDefect [(2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dm/1995/330#all:1/art:1-5: two lists
theorem par_repeat_2e057c323e70 : RepeatDefect [(1, 8), (8, 8)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/231#art:52: two lists (+ 23 more, also read wrongly)
theorem par_repeat_fd459325c4bc : RepeatDefect [(2, 2), (2, 4)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/289#art:1: two lists
theorem par_repeat_32705f3c4a36 : RepeatDefect [(2, 2), (2, 16)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2016/252#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_repeat_5e46f79ec133 : RepeatDefect [(1, 3), (3, 6)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/147#art:14: two lists
theorem par_repeat_976277112a3d : RepeatDefect [(1, 4), (4, 7)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/46#art:34: two lists (+ 2 more, also read wrongly)
theorem par_repeat_40d804480930 : RepeatDefect [(2, 2), (2, 9)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/147#art:5: two lists
theorem par_repeat_406a5e5f88f4 : RepeatDefect [(1, 2), (2, 9)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2016/176#art:2: two lists
theorem par_repeat_a0baa2def55f : RepeatDefect [(1, 9), (9, 14)]
    [(8, 9)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/747#comunita-europee:2: two columns, two lists
theorem par_repeat_3329ff0fe282 : RepeatDefect [(1, 2), (2, 3), (3, 3)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/217#art:1: outer and inner list (+ 3 more, also read wrongly)
theorem par_repeat_bd5cb1c41728 : RepeatDefect [(1, 2), (2, 6)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1990/460#art:12: broken line
theorem par_repeat_0e711eb70d0d : RepeatDefect [(2, 4), (4, 13)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1991/206#art:1: two lists (+ 2 more, also read wrongly)
theorem par_repeat_499e81da9ee1 : RepeatDefect [(5, 5), (5, 5)]
    [(0, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1991/206#art:2: two lists (+ 1 more, also read wrongly)
theorem par_repeat_bbf55a92c4bf : RepeatDefect [(5, 5), (5, 5), (5, 5)]
    [(0, 5), (1, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1992/548#art:18: two lists (+ 2 more, also read wrongly)
theorem par_repeat_14556609112f : RepeatDefect [(2, 2), (2, 10)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1993/327#art:1: two lists (+ 8 more, also read wrongly)
theorem par_repeat_fef615667bf0 : RepeatDefect [(2, 2), (2, 2), (2, 4)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1994/213#art:1: two lists (+ 3 more, also read wrongly)
theorem par_repeat_62c1d3f92602 : RepeatDefect [(1, 2), (2, 8)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1994/226#art:1: two lists (+ 4 more, also read wrongly)
theorem par_repeat_7af0140cc7d9 : RepeatDefect [(2, 2), (2, 8)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1996/689#art:1: two lists
theorem par_repeat_4e0ccf549a43 : RepeatDefect [(3, 5), (5, 6)]
    [(2, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1997/423#art:1: two lists
theorem par_repeat_4468a709f9d2 : RepeatDefect [(2, 2), (5, 5), (5, 6)]
    [(1, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1997/503#art:3: two lists
theorem par_repeat_c0e6588a5714 : RepeatDefect [(1, 2), (2, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1997/523#art:2: two lists
theorem par_repeat_2d5494933587 : RepeatDefect [(2, 2), (2, 2), (2, 11)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/50#art:1-4: outer and inner list
theorem par_repeat_7c3ee88c15c7 : RepeatDefect [(1, 3), (3, 5)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/1999/137#art:1: two lists (+ 2 more, also read wrongly)
theorem par_repeat_e6beb564c64a : RepeatDefect [(2, 4), (4, 4)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2000/110#art:1: two lists
theorem par_repeat_a8702a1ec819 : RepeatDefect [(1, 2), (2, 4), (4, 4)]
    [(1, 2), (4, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2001/281#art:1: two lists
theorem par_repeat_32673877a9a6 : RepeatDefect [(2, 2), (2, 3), (40, 40)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/decreto/2007/12#art:1: two lists
theorem par_repeat_61b64c424d87 : RepeatDefect [(2, 3), (3, 4)]
    [(1, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/423#art:1: two lists (+ 2 more, also read wrongly)
theorem par_repeat_b9d0a5bdd890 : RepeatDefect [(1, 6), (6, 6)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpcm/2018/78#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_82d69a5f6f2f : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 3)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1949/12#art:11: new heading
theorem par_repeat_3d36d2467d55 : RepeatDefect [(1, 2), (2, 29)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1952/1350#art:1: new heading (+ 1 more, also read wrongly)
theorem par_repeat_a9acdf4b74bd : RepeatDefect [(12, 13), (13, 13)]
    [(1, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/137#art:1: new heading (+ 1 more, also read wrongly)
theorem par_repeat_10dd700a0e4a : RepeatDefect [(7, 7), (7, 7)]
    [(0, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1388#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_3313c7861db3 : RepeatDefect [(10, 10), (10, 33)]
    [(0, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/243#art:1: new heading
theorem par_repeat_5124a29be59a : RepeatDefect [(11, 11), (11, 11)]
    [(0, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/724#art:1: two lists
theorem par_repeat_602940753da3 : RepeatDefect [(7, 10), (10, 12)]
    [(3, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/659#art:1: new heading (+ 1 more, also read wrongly)
theorem par_repeat_08c5998eae0b : RepeatDefect [(38, 38), (38, 44)]
    [(0, 38)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/274#art:1: new heading
theorem par_repeat_0fa6da04e61f : RepeatDefect [(18, 18), (18, 33)]
    [(0, 18)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/1077#art:115: two columns, new heading
theorem par_repeat_aa5f15a46f54 : RepeatDefect [(4, 4), (4, 4), (4, 4)]
    [(0, 4), (1, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/1146#art:1: two lists
theorem par_repeat_4390f1273273 : RepeatDefect [(1, 4), (4, 5), (5, 6)]
    [(3, 4), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/1216#art:1: two columns (+ 8 more, also read wrongly)
theorem par_repeat_e1a2fdff2187 : RepeatDefect [(1, 2), (2, 3), (3, 4)]
    [(1, 2), (3, 3)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/1216#art:1: two columns (+ 8 more, also read wrongly)
theorem par_repeat_436ab247157a : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 4)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/1216#art:1: two columns (+ 9 more, also read wrongly)
theorem par_repeat_470718dd3ca2 : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 7)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/1216#art:1: two columns (+ 7 more, also read wrongly)
theorem par_repeat_011dbd2714ad : RepeatDefect [(1, 2), (2, 3), (3, 4), (4, 6)]
    [(1, 2), (3, 3), (5, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/871#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_ffa35d825586 : RepeatDefect [(1, 18), (20, 20), (20, 20), (20, 20)]
    [(18, 20), (19, 20)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1982/133#art:1: two lists
theorem par_repeat_cdc64b00ebee : RepeatDefect [(1, 2), (6, 6), (6, 7)]
    [(2, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1983/1210#art:1: two lists
theorem par_repeat_e5e4ab37c260 : RepeatDefect [(1, 9), (9, 9), (9, 13), (13, 13), (13, 13)]
    [(8, 9), (9, 9), (14, 13), (15, 13)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/1179#art:1: two lists
theorem par_repeat_3214d78042a8 : RepeatDefect [(10, 10), (10, 10), (10, 10), (10, 10), (10, 10)]
    [(0, 10), (1, 10), (2, 10), (3, 10)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1987/266#art:20: two lists
theorem par_repeat_e8119c472077 : RepeatDefect [(2, 4), (4, 5)]
    [(2, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1991/85#art:1bis: broken line
theorem par_repeat_365aae47418b : RepeatDefect [(1, 4), (4, 13)]
    [(3, 4)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1994/375#decisioni:2: not an item number
theorem par_repeat_9343890d0f56 : RepeatDefect [(1, 6), (6, 6), (6, 9)]
    [(5, 6), (6, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1997/98#decisioni: two columns
theorem par_repeat_84d039e62b67 : RepeatDefect [(1, 5), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35), (35, 35)]
    [(5, 35), (6, 35), (7, 35), (8, 35), (9, 35), (10, 35), (11, 35), (12, 35), (13, 35), (14, 35), (15, 35), (16, 35), (17, 35), (18, 35), (19, 35), (20, 35), (21, 35), (22, 35), (23, 35), (24, 35), (25, 35), (26, 35), (27, 35), (28, 35), (29, 35), (30, 35), (31, 35)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1997/98#raccomandazione:17: two columns
theorem par_repeat_561b07560825 : RepeatDefect [(1, 4), (45, 45), (45, 45), (45, 45), (45, 45)]
    [(4, 45), (5, 45), (6, 45)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1998/138#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_d61a3c21d0c9 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/1999/510#art:4: two lists
theorem par_repeat_b030cddfa64b : RepeatDefect [(2, 2), (2, 2), (2, 6)]
    [(0, 2), (1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/412#art:1: two lists (+ 1 more, also read wrongly)
theorem par_repeat_a1208f0bc529 : RepeatDefect [(1, 2), (2, 7)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/dpr/2002/278#art:1: two lists
theorem par_repeat_bc4d05c65a36 : RepeatDefect [(2, 2), (2, 28)]
    [(0, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1989/189#raccomandazione: two columns, two lists
theorem par_repeat_f56ef1c02e5e : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2), (8, 2), (9, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1994/747#comunita-europee:2: new heading
theorem par_repeat_41501a9b2cd8 : RepeatDefect [(8, 11), (11, 11)]
    [(3, 11)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/211#protocollo-art:i: outer and inner list
theorem par_repeat_bf7610005503 : RepeatDefect [(1, 7), (7, 9)]
    [(6, 7)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1995/478#accordo-annesso:i: two columns
theorem par_repeat_2ed8e3a07ccc : RepeatDefect [(1, 9), (9, 11), (11, 14), (16, 16), (16, 24)]
    [(8, 9), (11, 11), (16, 16)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/127#art:17: two lists
theorem par_repeat_6ddfedc81a98 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 4), (36, 38), (40, 138)]
    [(0, 2), (1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1997/137#art:2: two lists
theorem par_repeat_434b8a1486e6 : RepeatDefect [(2, 2), (2, 2), (2, 2), (2, 2), (2, 2)]
    [(0, 2), (1, 2), (2, 2), (3, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/1999/208#art:2: two lists
theorem par_repeat_1afde87a8cfc : RepeatDefect [(1, 2), (2, 2), (2, 4)]
    [(1, 2), (2, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2006/125#protocollo-annesso:vii: two lists
theorem par_repeat_e1013a90f817 : RepeatDefect [(1, 2), (2, 3), (5, 11)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2007/215#accordo: outer and inner list
theorem par_repeat_b9b2f38673f6 : RepeatDefect [(1, 6), (6, 13)]
    [(5, 6)] := repeatDefect _ _ (by decide +kernel)
-- normativa/legge/2012/163#art:16: two lists
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p25550#text: number in the line
theorem par_jump_3af285dfeab8 : JumpDefect [(1, 13), (15, 28)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p26128#text: outer and inner list
theorem par_jump_e2c92c32637c : JumpDefect [(1, 2), (36, 40)]
    [(1, 2, 36)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p27451#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_bcc37ed2dfd8 : JumpDefect [(1, 3), (6, 10)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p27668#text: outer and inner list
theorem par_jump_202922708f48 : JumpDefect [(1, 5), (12, 14)]
    [(4, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p27808#text: outer and inner list
theorem par_jump_04de8bb3d50e : JumpDefect [(1, 2), (9, 13)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p29867#text: number in the line
theorem par_jump_15b9cfaa85be : JumpDefect [(1, 54), (56, 108)]
    [(53, 54, 56)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p30050#text: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_bcdba1a14b78 : JumpDefect [(1, 6), (12, 12)]
    [(5, 6, 12)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p30050#text: outer and inner list
theorem par_jump_e412797d468b : JumpDefect [(1, 6), (13, 31)]
    [(5, 6, 13)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p30165#text: number in the line (+ 2 more, also read wrongly)
theorem par_jump_b449d91843df : JumpDefect [(1, 5), (7, 11)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p30165#text: outer and inner list
theorem par_jump_e1567c1269b8 : JumpDefect [(1, 7), (12, 69)]
    [(6, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p30353#text: number in the line
theorem par_jump_9cfbdc6966a1 : JumpDefect [(1, 20), (30, 32)]
    [(19, 20, 30)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p31205#text: number in the line
theorem par_jump_f888a62b93a7 : JumpDefect [(1, 63), (73, 86)]
    [(62, 63, 73)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p31252#text: number in the line
theorem par_jump_4e119303c85b : JumpDefect [(1, 4), (6, 17)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/07/p31387#text: number in the line
theorem par_jump_a4727a5e46af : JumpDefect [(1, 1), (3, 23)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31590#text: number in the line
theorem par_jump_f899c0b26047 : JumpDefect [(1, 1), (4, 19)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31648#text: number in the line
theorem par_jump_fdb90e274649 : JumpDefect [(1, 44), (99, 205)]
    [(43, 44, 99)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31753#text: outer and inner list
theorem par_jump_b911cf3bb8f1 : JumpDefect [(1, 2), (11, 24)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31761#text: number in the line
theorem par_jump_d4615dcd4215 : JumpDefect [(1, 1), (3, 18)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- autorita/agcm/2026/09/p31791#text: number in the line
theorem par_jump_0680faa94cdd : JumpDefect [(1, 8), (10, 44)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1989/69#art:5: number in the line (+ 2 more, also read wrongly)
theorem par_jump_e0c9acad7a1b : JumpDefect [(2, 3), (5, 6)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1993/331#art:49: broken line
theorem par_jump_156d4d66e88a : JumpDefect [(1, 1), (335, 335)]
    [(0, 1, 335)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1994/26#art:24: number in the line (+ 1 more, also read wrongly)
theorem par_jump_395c9d61b6e2 : JumpDefect [(2, 4), (6, 7)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/1996/669#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f636c599a572 : JumpDefect [(2, 2), (4, 6)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2002/138#art:3: number in the line
theorem par_jump_aa8405b2a5fa : JumpDefect [(2, 2), (4, 13)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2002/210#art:1: number in the line
theorem par_jump_3e392fcb13d5 : JumpDefect [(2, 2), (4, 15)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2003/269#art:39: broken line
theorem par_jump_7301e3d011e5 : JumpDefect [(1, 2), (496, 496)]
    [(1, 2, 496)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2003/354#art:3: number in the line (+ 2 more, also read wrongly)
theorem par_jump_c6d8456e840c : JumpDefect [(2, 3), (6, 6)]
    [(1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/203#art:3bis: number in the line
theorem par_jump_a2bd096edee3 : JumpDefect [(2, 5), (10, 10)]
    [(3, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/35#art:2: outer and inner list
theorem par_jump_ded09e87dd4f : JumpDefect [(1, 3), (28, 33)]
    [(2, 3, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2005/35#art:2: outer and inner list
theorem par_jump_336eb691344b : JumpDefect [(1, 13), (34, 43)]
    [(12, 13, 34)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2006/223#art:36: outer and inner list
theorem par_jump_a4cbe4002878 : JumpDefect [(1, 3), (28, 34)]
    [(2, 3, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2010/102#art:4: number in the line
theorem par_jump_6285e6cb6d60 : JumpDefect [(11, 11), (14, 25), (27, 32)]
    [(0, 11, 14), (12, 25, 27)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2014/66#art:27: number in the line (+ 7 more, also read wrongly)
theorem par_jump_b3efe10eca44 : JumpDefect [(1, 1), (3, 9)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2014/91#art:20: number in the line (+ 11 more, also read wrongly)
theorem par_jump_002b8cb4749d : JumpDefect [(1, 2), (4, 8)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2017/50#art:64bis: number in the line
theorem par_jump_938f4cab90fd : JumpDefect [(2, 4), (7, 7)]
    [(2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#atto-allegato:i-4: number in the line
theorem par_jump_a75f4b6efc9e : JumpDefect [(1, 4), (6, 21)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2020/34#art:26: number in the line
theorem par_jump_72891b74f023 : JumpDefect [(13, 17), (19, 21)]
    [(4, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legge/2021/73#art:66: number in the line
theorem par_jump_8e35cceeecd6 : JumpDefect [(2, 2), (18, 21)]
    [(0, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_1eab19c69b1d : JumpDefect [(1, 1), (7, 7)]
    [(0, 1, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2000/47#art:3: number in the line
theorem par_jump_b8f7a280a28b : JumpDefect [(6, 6), (8, 8), (10, 10), (13, 13)]
    [(0, 6, 8), (1, 8, 10), (2, 10, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2000/47#art:15: number in the line
theorem par_jump_3effd6723f51 : JumpDefect [(3, 3), (12, 12), (14, 14), (18, 18), (22, 22), (25, 25)]
    [(0, 3, 12), (1, 12, 14), (2, 14, 18), (3, 18, 22), (4, 22, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/415#allegati: outer and inner list
theorem par_jump_032411250725 : JumpDefect [(1, 6), (11, 11)]
    [(5, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/67#art:4: outer and inner list
theorem par_jump_3a54476868b1 : JumpDefect [(1, 3), (10, 10)]
    [(2, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/67#art:4: outer and inner list (+ 5 more, also read wrongly)
theorem par_jump_ecd9ad1d5997 : JumpDefect [(1, 4), (11, 11)]
    [(3, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/67#art:5: outer and inner list
theorem par_jump_f22be28718dc : JumpDefect [(1, 4), (16, 17)]
    [(3, 4, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2001/67#art:5: number in the line
theorem par_jump_81cdc7eaec93 : JumpDefect [(1, 5), (11, 11)]
    [(4, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1983/305#allegati-allegato:iii: number in the line (+ 2 more, also read wrongly)
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2002/9#art:3: items between, number in the line
theorem par_jump_ecf6792b2f4c : JumpDefect [(2, 4), (8, 9), (12, 14)]
    [(2, 4, 8), (4, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_1b80917f5314 : JumpDefect [(1, 2), (7, 7)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2003/6#art:1: number in the line
theorem par_jump_5f704a3241d8 : JumpDefect [(1, 15), (17, 22)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2005/217#art:59: number in the line
theorem par_jump_17d90f81a3ca : JumpDefect [(3, 3), (5, 7)]
    [(0, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_d74ec2ddff26 : JumpDefect [(1, 5), (13, 13)]
    [(4, 5, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_70ab9fd30802 : JumpDefect [(1, 3), (15, 15)]
    [(2, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_37a4dcf1b2b7 : JumpDefect [(1, 3), (16, 16)]
    [(2, 3, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_ffc0d506eff3 : JumpDefect [(1, 2), (17, 17)]
    [(1, 2, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_1039cf6c3690 : JumpDefect [(1, 6), (19, 19)]
    [(5, 6, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_b63530727367 : JumpDefect [(1, 3), (20, 20)]
    [(2, 3, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_c09e45bba5f7 : JumpDefect [(1, 5), (21, 21)]
    [(4, 5, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_89069cfe9f7d : JumpDefect [(1, 5), (22, 22)]
    [(4, 5, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_d8d94ff5e383 : JumpDefect [(1, 7), (24, 24)]
    [(6, 7, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_d238e17c04d7 : JumpDefect [(1, 4), (25, 25)]
    [(3, 4, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_164719695caf : JumpDefect [(1, 4), (26, 26)]
    [(3, 4, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_2c443d665388 : JumpDefect [(1, 3), (27, 27)]
    [(2, 3, 27)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_76ef902370e3 : JumpDefect [(1, 4), (28, 28)]
    [(3, 4, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_9e785cd7bee4 : JumpDefect [(1, 4), (29, 29)]
    [(3, 4, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_f9b5b182f1dc : JumpDefect [(1, 9), (30, 30)]
    [(8, 9, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_7a24d3fe9924 : JumpDefect [(1, 1), (32, 32)]
    [(0, 1, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_741b2a6413c5 : JumpDefect [(1, 5), (33, 33)]
    [(4, 5, 33)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_141e9b2ad650 : JumpDefect [(1, 1), (34, 34)]
    [(0, 1, 34)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_3af770883fdc : JumpDefect [(1, 5), (35, 35)]
    [(4, 5, 35)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_42d35e66de1a : JumpDefect [(1, 6), (36, 36)]
    [(5, 6, 36)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_cb8daf295b66 : JumpDefect [(1, 4), (37, 37)]
    [(3, 4, 37)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_49f2d00c3d18 : JumpDefect [(1, 4), (38, 38)]
    [(3, 4, 38)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_e8537301136d : JumpDefect [(1, 1), (39, 39)]
    [(0, 1, 39)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_2c3d93c7b95e : JumpDefect [(1, 1), (40, 40)]
    [(0, 1, 40)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_49a57c2d6c99 : JumpDefect [(1, 3), (42, 42)]
    [(2, 3, 42)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_f65c10773d09 : JumpDefect [(1, 1), (43, 43)]
    [(0, 1, 43)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_0c3b5643af5f : JumpDefect [(1, 1), (45, 45)]
    [(0, 1, 45)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_5b85df64dced : JumpDefect [(1, 2), (46, 46)]
    [(1, 2, 46)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_f274d2769e30 : JumpDefect [(1, 1), (47, 47)]
    [(0, 1, 47)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_71d8caee173d : JumpDefect [(1, 3), (48, 48)]
    [(2, 3, 48)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_8851078749fd : JumpDefect [(1, 3), (49, 49)]
    [(2, 3, 49)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_ac8be25ca060 : JumpDefect [(1, 2), (50, 50)]
    [(1, 2, 50)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_02681e7de2ca : JumpDefect [(1, 3), (51, 51)]
    [(2, 3, 51)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_97e17ad739f0 : JumpDefect [(1, 2), (52, 52)]
    [(1, 2, 52)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_82057abf280b : JumpDefect [(1, 1), (53, 53)]
    [(0, 1, 53)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_379505ee93c5 : JumpDefect [(1, 3), (54, 54)]
    [(2, 3, 54)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_a9d7a7df437b : JumpDefect [(1, 4), (55, 55)]
    [(3, 4, 55)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_bd9c9e2b39f2 : JumpDefect [(1, 2), (56, 56)]
    [(1, 2, 56)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_a09fdf441448 : JumpDefect [(1, 2), (57, 57)]
    [(1, 2, 57)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_7295ff323a44 : JumpDefect [(1, 2), (58, 58)]
    [(1, 2, 58)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_678fde474f2e : JumpDefect [(1, 3), (59, 59)]
    [(2, 3, 59)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_7c88c3a1296a : JumpDefect [(1, 7), (60, 60)]
    [(6, 7, 60)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_807cbdeb5b0d : JumpDefect [(1, 4), (61, 61)]
    [(3, 4, 61)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_8d561d4b08a8 : JumpDefect [(1, 1), (62, 62)]
    [(0, 1, 62)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_6485c8bb4079 : JumpDefect [(1, 1), (63, 63)]
    [(0, 1, 63)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_ca9d9a08bd51 : JumpDefect [(1, 3), (64, 64)]
    [(2, 3, 64)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_1ec7402b5684 : JumpDefect [(1, 3), (65, 65)]
    [(2, 3, 65)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice: outer and inner list
theorem par_jump_7e326c3e66ed : JumpDefect [(1, 4), (66, 66)]
    [(3, 4, 66)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: another series
theorem par_jump_c04d6178fbeb : JumpDefect [(4, 8), (67, 67)]
    [(4, 8, 67)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_96d46f103f55 : JumpDefect [(1, 2), (68, 68)]
    [(1, 2, 68)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_918ca0f31143 : JumpDefect [(1, 4), (69, 69)]
    [(3, 4, 69)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_601e8345ef78 : JumpDefect [(1, 4), (70, 70)]
    [(3, 4, 70)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_6c8a042e5794 : JumpDefect [(1, 2), (71, 71)]
    [(1, 2, 71)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_17a3501fd6da : JumpDefect [(1, 2), (72, 72)]
    [(1, 2, 72)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_58b5bdc5fde7 : JumpDefect [(1, 1), (73, 73)]
    [(0, 1, 73)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_761f934e8d38 : JumpDefect [(1, 3), (74, 74)]
    [(2, 3, 74)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_d7550af739f6 : JumpDefect [(1, 1), (75, 75)]
    [(0, 1, 75)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_d261ce3e7cb5 : JumpDefect [(1, 3), (76, 76)]
    [(2, 3, 76)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_e694fd6d5787 : JumpDefect [(1, 1), (78, 78)]
    [(0, 1, 78)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_681b61b7d5f0 : JumpDefect [(1, 2), (79, 79)]
    [(1, 2, 79)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_b47e281b86f5 : JumpDefect [(1, 3), (80, 80)]
    [(2, 3, 80)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_063516ca6983 : JumpDefect [(1, 7), (81, 81)]
    [(6, 7, 81)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_a4162e06b220 : JumpDefect [(1, 2), (82, 82)]
    [(1, 2, 82)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_2c8ae473694b : JumpDefect [(1, 5), (83, 83)]
    [(4, 5, 83)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_9c1b3b57d85d : JumpDefect [(1, 2), (84, 84)]
    [(1, 2, 84)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_96f2fe363f68 : JumpDefect [(1, 2), (85, 85)]
    [(1, 2, 85)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_de81f62ccd5a : JumpDefect [(1, 3), (86, 86)]
    [(2, 3, 86)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_acecab78d7f3 : JumpDefect [(1, 5), (87, 87)]
    [(4, 5, 87)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_3752a0aad27c : JumpDefect [(1, 1), (89, 89)]
    [(0, 1, 89)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_02f57008377f : JumpDefect [(1, 1), (90, 90)]
    [(0, 1, 90)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2006/159#codice:2: outer and inner list
theorem par_jump_b39bf0ebca2b : JumpDefect [(1, 1), (91, 91)]
    [(0, 1, 91)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1952/1697#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_ad99c5c1ff9d : JumpDefect [(1, 6), (8, 9)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2007/22#allegati-allegato:mi-1: number in the line
theorem par_jump_6608c6608d24 : JumpDefect [(2, 6), (9, 10)]
    [(4, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2008/120#art:1: number in the line
theorem par_jump_18855eb39c2d : JumpDefect [(1, 2), (7, 9)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2008/4#art:2: outer and inner list
theorem par_jump_52813f2af408 : JumpDefect [(1, 5), (19, 20)]
    [(4, 5, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2008/4#art:2: outer and inner list
theorem par_jump_eae83634de73 : JumpDefect [(1, 1), (21, 22)]
    [(0, 1, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2008/4#art:2: outer and inner list
theorem par_jump_79e449c3664d : JumpDefect [(1, 7), (24, 29)]
    [(6, 7, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2008/4#art:2: outer and inner list
theorem par_jump_0325992c5202 : JumpDefect [(1, 5), (30, 43)]
    [(4, 5, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2008/4#art:2: outer and inner list
theorem par_jump_2c9de8ac9209 : JumpDefect [(1, 10), (44, 47)]
    [(9, 10, 44)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/557#ccnl-dipendenti-aziende-municipalizzate-del-gas-allegato: number in the line
theorem par_jump_ab24325bb946 : JumpDefect [(1, 7), (9, 12)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2009/106#art:26: number in the line
theorem par_jump_123a2af80041 : JumpDefect [(5, 6), (8, 9)]
    [(1, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/141#art:8: outer and inner list
theorem par_jump_ce1ff896e5d2 : JumpDefect [(1, 4), (12, 12)]
    [(3, 4, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1988/132#art:1: outer and inner list (+ 3 more, also read wrongly)
theorem par_jump_7b294471e553 : JumpDefect [(1, 3), (5, 8)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/205#art:30: number in the line
theorem par_jump_d1c10134c61a : JumpDefect [(1, 8), (11, 15)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2014/77#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_7c819b16b9e2 : JumpDefect [(1, 3), (5, 9)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/27#art:3: outer and inner list
theorem par_jump_db4a1b879937 : JumpDefect [(1, 4), (9, 9)]
    [(3, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/27#art:3: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_4a6cc3925002 : JumpDefect [(1, 2), (15, 15)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/27#art:3: outer and inner list
theorem par_jump_7d78e6c23430 : JumpDefect [(1, 2), (16, 17)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/27#art:3: outer and inner list
theorem par_jump_adac0eef8a95 : JumpDefect [(1, 2), (18, 25)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2010/66#art:2270: number in the line
theorem par_jump_8dc8c7e9c67f : JumpDefect [(1, 10), (12, 36)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2011/28#art:13: number in the line
theorem par_jump_04eefd836eaa : JumpDefect [(1, 2), (5, 9)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/149#art:7: number in the line (+ 1 more, also read wrongly)
theorem par_jump_2f1f2ee9cd48 : JumpDefect [(1, 1), (4, 7)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/20#art:1: items between
theorem par_jump_b198849784ac : JumpDefect [(2, 11), (15, 15), (18, 18)]
    [(9, 11, 15), (10, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/47#art:1: outer and inner list
theorem par_jump_25981125d0c2 : JumpDefect [(1, 4), (15, 19)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2012/47#art:1: outer and inner list
theorem par_jump_78b171d3a691 : JumpDefect [(1, 5), (20, 20)]
    [(4, 5, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2013/154#art:98: number in the line
theorem par_jump_9568a5c11128 : JumpDefect [(1, 1), (4, 5), (8, 9)]
    [(0, 1, 4), (2, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/112#art:1: number in the line
theorem par_jump_4b6d65ce314c : JumpDefect [(1, 6), (8, 20)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/126#art:1: number in the line
theorem par_jump_cbc9377916e8 : JumpDefect [(1, 2), (9, 57)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/17#art:1: number in the line
theorem par_jump_2da594bd798d : JumpDefect [(1, 2), (7, 19)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/17#art:1: outer and inner list
theorem par_jump_1294cf3cbe13 : JumpDefect [(1, 6), (20, 26)]
    [(5, 6, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/17#art:1: outer and inner list
theorem par_jump_609da6e3ff0f : JumpDefect [(1, 3), (27, 32)]
    [(2, 3, 27)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/44#art:14: number in the line (+ 1 more, also read wrongly)
theorem par_jump_fadd6e652dbf : JumpDefect [(1, 14), (16, 17)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/46#art:20: number in the line
theorem par_jump_45094956d6eb : JumpDefect [(1, 11), (16, 16)]
    [(10, 11, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2014/46#art:24: number in the line
theorem par_jump_c6c7ce82445d : JumpDefect [(1, 18), (20, 22)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/147#art:5: number in the line
theorem par_jump_68f67e853fbd : JumpDefect [(2, 3), (5, 12)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/147#art:8: number in the line (+ 2 more, also read wrongly)
theorem par_jump_147e29662a3b : JumpDefect [(1, 3), (5, 12)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/151#art:10: number in the line (+ 3 more, also read wrongly)
theorem par_jump_782a0ebfba28 : JumpDefect [(1, 8), (10, 10)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/151#art:20: number in the line (+ 2 more, also read wrongly)
theorem par_jump_9ed2eff3d2d4 : JumpDefect [(1, 4), (6, 13)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/151#art:20: number in the line
theorem par_jump_bc3298bdf261 : JumpDefect [(1, 19), (23, 26)]
    [(18, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/66#art:2: number in the line (+ 3 more, also read wrongly)
theorem par_jump_716b153f9116 : JumpDefect [(1, 5), (8, 9)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2015/66#art:3: number in the line
theorem par_jump_209bdd5ec950 : JumpDefect [(1, 3), (5, 10), (12, 14)]
    [(2, 3, 5), (8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2020/101#art:158: number in the line (+ 3 more, also read wrongly)
theorem par_jump_7f808b8d247e : JumpDefect [(1, 4), (6, 11)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2016/169#art:6: number in the line (+ 2 more, also read wrongly)
theorem par_jump_fa7d4348fcf9 : JumpDefect [(1, 1), (3, 3), (5, 5)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2016/176#art:2: outer and inner list
theorem par_jump_65a0ff25449b : JumpDefect [(1, 3), (15, 28)]
    [(2, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/218#art:1: number in the line
theorem par_jump_b84e1cc2fa46 : JumpDefect [(1, 1), (4, 4), (8, 9)]
    [(0, 1, 4), (1, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/37#art:2: number in the line
theorem par_jump_20f49c784258 : JumpDefect [(1, 2), (8, 11)]
    [(1, 2, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/56#art:22: number in the line
theorem par_jump_7f2e6aadeaa4 : JumpDefect [(2, 2), (4, 14)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/56#art:68: number in the line
theorem par_jump_9e45a5cbe6b8 : JumpDefect [(2, 8), (10, 10)]
    [(6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/56#art:125: number in the line
theorem par_jump_5f5d87a49bb6 : JumpDefect [(2, 9), (11, 17)]
    [(7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2017/95#art:42: new heading
theorem par_jump_e7b53a69fc21 : JumpDefect [(4, 14), (973, 973)]
    [(10, 14, 973)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2018/104#art:7: number in the line
theorem par_jump_83323c7207f8 : JumpDefect [(2, 3), (5, 5), (11, 11)]
    [(1, 3, 5), (2, 5, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2020/101#art:109: number in the line (+ 1 more, also read wrongly)
theorem par_jump_9141cdbf4e5f : JumpDefect [(1, 8), (10, 11)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2021/20#allegati-allegato:ix: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_28f72ea92531 : JumpDefect [(1, 2), (6, 6)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2021/20#allegati-allegato:ix: outer and inner list
theorem par_jump_8ba7a5f0dc63 : JumpDefect [(1, 3), (7, 8)]
    [(2, 3, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2022/149#art:23: number in the line (+ 2 more, also read wrongly)
theorem par_jump_d3bc0d7a947e : JumpDefect [(2, 4), (6, 6)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/117#testo:unic~2: outer and inner list
theorem par_jump_e6ce272ebdfd : JumpDefect [(1, 3), (8, 14)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/117#testo:unic~2: outer and inner list
theorem par_jump_d939b2c53b20 : JumpDefect [(1, 5), (15, 19)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/10#tabelle: number in the line
theorem par_jump_a53b543cee17 : JumpDefect [(1, 114), (116, 123)]
    [(113, 114, 116)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/117#testo:unic~2: outer and inner list
theorem par_jump_9bf86126b9b1 : JumpDefect [(1, 3), (41, 54)]
    [(2, 3, 41)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/117#testo:unic~2: outer and inner list
theorem par_jump_401f1c2081f2 : JumpDefect [(1, 6), (56, 57)]
    [(5, 6, 56)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto-legislativo/2026/141#testo:unic/art:263: number in the line
theorem par_jump_5fd12345d642 : JumpDefect [(1, 7), (9, 20)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1987/600#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8c5198aaee7a : JumpDefect [(1, 2), (6, 12)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1988/132#art:1: outer and inner list
theorem par_jump_c02880e12fa3 : JumpDefect [(1, 2), (9, 12)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1988/132#art:1: outer and inner list
theorem par_jump_ba60656c8fbe : JumpDefect [(1, 3), (13, 14)]
    [(2, 3, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1990/281#art:1: number in the line
theorem par_jump_e910410e7378 : JumpDefect [(1, 12), (14, 18)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#atto-allegato:vi: outer and inner list
theorem par_jump_c7155816d938 : JumpDefect [(1, 3), (8, 8)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line
theorem par_jump_15ae2a157b2d : JumpDefect [(1, 2), (6, 8)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1991/446#art:2: number in the line
theorem par_jump_ae669a607dae : JumpDefect [(1, 1), (4, 4), (7, 7), (16, 16)]
    [(0, 1, 4), (1, 4, 7), (2, 7, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1993/541#art:7: outer and inner list
theorem par_jump_0f05f2bc3184 : JumpDefect [(1, 5), (10, 11)]
    [(4, 5, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1996/413#art:14: number in the line
theorem par_jump_49f14c1394ac : JumpDefect [(1, 1), (8, 8), (13, 13), (16, 16), (18, 18), (20, 21), (24, 24), (26, 26)]
    [(0, 1, 8), (1, 8, 13), (2, 13, 16), (3, 16, 18), (4, 18, 20), (6, 21, 24), (7, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1996/413#art:14: number in the line
theorem par_jump_e5866601b99b : JumpDefect [(1, 2), (6, 7), (12, 13)]
    [(1, 2, 6), (3, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1997/290#art:1: number in the line
theorem par_jump_e7bdf3ac7619 : JumpDefect [(2, 4), (6, 8)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1998/358#tabelle: number in the line
theorem par_jump_92768b000b38 : JumpDefect [(1, 4), (6, 9), (11, 11)]
    [(3, 4, 6), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1999/340#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_9b4c1d41028b : JumpDefect [(1, 9), (11, 12)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/1999/349#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2000/380#art:1-2: outer and inner list
theorem par_jump_219959c21ce2 : JumpDefect [(1, 2), (13, 41)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2000/380#art:1-2: outer and inner list
theorem par_jump_b2828cef1da3 : JumpDefect [(1, 2), (42, 51)]
    [(1, 2, 42)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2000/380#art:3: outer and inner list, number in the line
theorem par_jump_8bff6f66ee07 : JumpDefect [(1, 2), (4, 41), (43, 51)]
    [(1, 2, 4), (39, 41, 43)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_a0cfa4ae874e : JumpDefect [(1, 2), (11, 11)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list (+ 2 more, also read wrongly)
theorem par_jump_8574c692ec0e : JumpDefect [(1, 2), (13, 13)]
    [(1, 2, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_fd21c4b3b61c : JumpDefect [(1, 2), (14, 14)]
    [(1, 2, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_111522b6a76e : JumpDefect [(1, 2), (16, 16)]
    [(1, 2, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_d4a3a80f284a : JumpDefect [(1, 6), (20, 20)]
    [(5, 6, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_e85c02eda6cc : JumpDefect [(1, 7), (21, 21)]
    [(6, 7, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_0c5e56d18fa4 : JumpDefect [(1, 3), (22, 22)]
    [(2, 3, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_4680e8d2659e : JumpDefect [(1, 11), (23, 23)]
    [(10, 11, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_ec3ec06443c5 : JumpDefect [(1, 9), (24, 24)]
    [(8, 9, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_58c483c7116b : JumpDefect [(1, 12), (26, 26)]
    [(11, 12, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_7ded435dd993 : JumpDefect [(1, 6), (29, 29)]
    [(5, 6, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_b3e94c2f40e9 : JumpDefect [(1, 1), (30, 30)]
    [(0, 1, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_ef573e94db79 : JumpDefect [(1, 7), (31, 31)]
    [(6, 7, 31)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_46782b5bf7fa : JumpDefect [(1, 9), (32, 32)]
    [(8, 9, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_0c0a0f5fc736 : JumpDefect [(1, 2), (33, 33)]
    [(1, 2, 33)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_976f94ecab47 : JumpDefect [(1, 8), (34, 34)]
    [(7, 8, 34)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_0fa236e199f7 : JumpDefect [(1, 1), (35, 35)]
    [(0, 1, 35)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_5d4bcbc5f4ee : JumpDefect [(1, 5), (36, 36)]
    [(4, 5, 36)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_42da7b3a4d3f : JumpDefect [(1, 7), (37, 37)]
    [(6, 7, 37)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_bcd01fef4c8a : JumpDefect [(1, 4), (39, 39)]
    [(3, 4, 39)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_283229bcda56 : JumpDefect [(1, 10), (40, 40)]
    [(9, 10, 40)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_10c9e3d94bec : JumpDefect [(1, 2), (41, 42)]
    [(1, 2, 41)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/228#art:1: outer and inner list
theorem par_jump_dc367a30ff5b : JumpDefect [(1, 8), (43, 43)]
    [(7, 8, 43)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_980d1c5d0829 : JumpDefect [(1, 2), (9, 9)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_932236ca1f9c : JumpDefect [(1, 4), (15, 15)]
    [(3, 4, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_9bd132af09d8 : JumpDefect [(1, 5), (17, 17)]
    [(4, 5, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_b303d02a888f : JumpDefect [(1, 2), (18, 18)]
    [(1, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_5e41f59bc5d8 : JumpDefect [(1, 3), (19, 19)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_6a1eda00f669 : JumpDefect [(1, 1), (20, 20)]
    [(0, 1, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_7930d89bacf1 : JumpDefect [(1, 4), (21, 21)]
    [(3, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_09504fab9aeb : JumpDefect [(1, 1), (22, 22)]
    [(0, 1, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_0bb4bc2df453 : JumpDefect [(1, 1), (24, 24)]
    [(0, 1, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_794c73335471 : JumpDefect [(1, 4), (27, 28)]
    [(3, 4, 27)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_295bd42d0d6b : JumpDefect [(1, 1), (29, 29)]
    [(0, 1, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_9cd9b95020ac : JumpDefect [(1, 7), (30, 30)]
    [(6, 7, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_5a369f757112 : JumpDefect [(1, 1), (31, 31)]
    [(0, 1, 31)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_51eeaaedb528 : JumpDefect [(1, 11), (32, 32)]
    [(10, 11, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_07ccd0c27791 : JumpDefect [(1, 8), (33, 33)]
    [(7, 8, 33)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_7b52ca85033f : JumpDefect [(1, 2), (34, 34)]
    [(1, 2, 34)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_16ef0cb701d2 : JumpDefect [(1, 4), (35, 35)]
    [(3, 4, 35)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_af86ac923cc5 : JumpDefect [(1, 2), (38, 38)]
    [(1, 2, 38)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_9107c21b02ff : JumpDefect [(1, 3), (40, 40)]
    [(2, 3, 40)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_518f632080be : JumpDefect [(1, 1), (41, 41)]
    [(0, 1, 41)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2004/229#art:1: outer and inner list
theorem par_jump_27ac26051b5f : JumpDefect [(1, 2), (42, 42)]
    [(1, 2, 42)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2010/119#art:1: number in the line
theorem par_jump_0cbdf309158d : JumpDefect [(2, 2), (6, 7)]
    [(0, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2012/140#assistenti-sociali-tabella-a: number in the line (+ 1 more, also read wrongly)
theorem par_jump_fab604d87e5a : JumpDefect [(1, 3), (5, 16), (18, 45)]
    [(2, 3, 5), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2012/144#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_ce51a7ef1ef1 : JumpDefect [(1, 8), (10, 13)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/110#art:1: number in the line
theorem par_jump_1f862ed5b311 : JumpDefect [(1, 1), (3, 7), (9, 13)]
    [(0, 1, 3), (5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/45#art:6: number in the line (+ 1 more, also read wrongly)
theorem par_jump_844f90b11259 : JumpDefect [(1, 4), (6, 14)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/81#art:1: number in the line
theorem par_jump_910aef332cf2 : JumpDefect [(1, 2), (6, 6), (8, 8)]
    [(1, 2, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2013/81#art:1: number in the line
theorem par_jump_698d1f06fcfd : JumpDefect [(1, 23), (25, 28)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2014/136#art:1: number in the line
theorem par_jump_26695e2abfbe : JumpDefect [(1, 6), (10, 10), (12, 40), (42, 43)]
    [(5, 6, 10), (6, 10, 12), (35, 40, 42)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2015/228#art:1: number in the line
theorem par_jump_e450ab297f69 : JumpDefect [(1, 24), (29, 61)]
    [(23, 24, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2015/32#art:1: number in the line (+ 3 more, also read wrongly)
theorem par_jump_923caac27476 : JumpDefect [(1, 1), (4, 6)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2018/17#art:1: number in the line
theorem par_jump_9c380033b733 : JumpDefect [(1, 11), (13, 20)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/decreto/2022/194#art:1: number in the line
theorem par_jump_ed49bdafdead : JumpDefect [(23, 23), (25, 28)]
    [(0, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dm/1995/330#all:1/art:1-2: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_83fbf542c3b8 : JumpDefect [(1, 2), (12, 12)]
    [(1, 2, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dm/1995/330#all:1/art:1-5: number in the line
theorem par_jump_4271936a1c7d : JumpDefect [(6, 6), (8, 9)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dm/1995/330#all:1/art:1-6: outer and inner list
theorem par_jump_b1e5dc9d5aaa : JumpDefect [(1, 5), (15, 15)]
    [(4, 5, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpcm/1994/770#art:1: another series
theorem par_jump_cd040efa1fa9 : JumpDefect [(2, 5), (32, 34)]
    [(3, 5, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1949/1169#art:1: items between (+ 1 more, also read wrongly)
theorem par_jump_c00844473a8f : JumpDefect [(1, 5), (28, 34)]
    [(4, 5, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1949/451#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_b35a0e30adb6 : JumpDefect [(1, 3), (6, 6), (8, 8), (10, 10)]
    [(2, 3, 6), (3, 6, 8), (4, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1950/1278#art:1: new heading
theorem par_jump_ac3e3043041e : JumpDefect [(1, 3), (17, 18)]
    [(2, 3, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1951/1827#art:46: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8e59c2fb8888 : JumpDefect [(1, 3), (7, 7), (11, 11)]
    [(2, 3, 7), (3, 7, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/34#art:1: number in the line
theorem par_jump_b683b8de9579 : JumpDefect [(1, 21), (23, 26)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/799#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_8e6d3cdf27ce : JumpDefect [(12, 12), (15, 19), (22, 22), (43, 47)]
    [(0, 12, 15), (5, 19, 22), (6, 22, 43)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/801#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_82314f50b4a2 : JumpDefect [(1, 11), (14, 14)]
    [(10, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1955/896#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_51ad124b5aad : JumpDefect [(3, 3), (10, 12)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/1156#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_ce2c29ee9a73 : JumpDefect [(1, 3), (15, 17)]
    [(2, 3, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1956/1156#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_b2c70317ad0a : JumpDefect [(1, 2), (38, 43)]
    [(1, 2, 38)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line (+ 2 more, also read wrongly)
theorem par_jump_c243b5f55421 : JumpDefect [(1, 2), (4, 9)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/1159#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_9c979fbc8b3d : JumpDefect [(1, 9), (21, 22)]
    [(8, 9, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/315#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_eb8e32d2d2fe : JumpDefect [(13, 18), (28, 28)]
    [(5, 18, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/317#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_b7cfa6e0c009 : JumpDefect [(18, 18), (44, 45)]
    [(0, 18, 44)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1957/361#testo:unic/art:19: number in the line (+ 1 more, also read wrongly)
theorem par_jump_2672dcafb023 : JumpDefect [(1, 1), (5, 6)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/1388#art:17: number in the line
theorem par_jump_1600be703ebd : JumpDefect [(1, 2), (4, 20), (22, 24)]
    [(1, 2, 4), (18, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1959/798#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_789887807885 : JumpDefect [(1, 2), (4, 16)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1025#ccnl:11/novembre:1958/addetti-industria-olii-da-semi-e-grassi-alimentari-parte:i/art:11-3:
--   number in the line
theorem par_jump_d57ca07f2a38 : JumpDefect [(8, 8), (10, 10)]
    [(0, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1069#ccnl-lavoratori-dell-alimentazione-dolciaria-parte:i/art:13: number in the line
theorem par_jump_42d33b89864e : JumpDefect [(1, 6), (8, 13)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1107#ccnl-del:18/aprile:1958/industria-degli-estratti-alimentari-allegato:n2/art:1: number in
--   the line
theorem par_jump_ed22dbdfd76e : JumpDefect [(1, 4), (6, 16)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1312#ccnl-del:23/ottobre:1958/art:11~2: number in the line
theorem par_jump_5b5bd97f9feb : JumpDefect [(7, 7), (12, 12)]
    [(0, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1347#ccnl:22/gennaio:1959/part:ii/art:12: number in the line (+ 1 more, also read wrongly)
theorem par_jump_fc32ae064f1e : JumpDefect [(1, 2), (5, 6)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1433#ccnl:25/luglio:1959/art:5: number in the line
theorem par_jump_79eb9b8293f9 : JumpDefect [(1, 21), (23, 35)]
    [(20, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1433#ccnl:25/luglio:1959/art:5: number in the line
theorem par_jump_59729913a20b : JumpDefect [(1, 19), (21, 32)]
    [(18, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1433#ccnl:25/luglio:1959/art:5: number in the line
theorem par_jump_8eb2d327098e : JumpDefect [(1, 6), (8, 24), (26, 29)]
    [(5, 6, 8), (22, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1437#art:1: number in the line
theorem par_jump_43239c8abd46 : JumpDefect [(1, 6), (8, 18), (20, 43), (46, 55), (57, 58), (60, 78), (80, 80), (82, 113), (115, 116), (118, 121), (123, 124), (127, 143), (145, 146)]
    [(5, 6, 8), (16, 18, 20), (40, 43, 46), (50, 55, 57), (52, 58, 60), (71, 78, 80), (72, 80, 82), (104, 113, 115), (106, 116, 118), (110, 121, 123), (112, 124, 127), (129, 143, 145)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1443#ccnl-del:28/marzo:1958/part:v: number in the line
theorem par_jump_bc13fd500c66 : JumpDefect [(1, 1), (9, 10), (15, 15), (36, 37)]
    [(0, 1, 9), (2, 10, 15), (3, 15, 36)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1443#ccnl-del:28/marzo:1958/part:v: number in the line
theorem par_jump_9b0b26a2a381 : JumpDefect [(1, 1), (4, 4), (7, 7), (20, 20), (30, 30)]
    [(0, 1, 4), (1, 4, 7), (2, 7, 20), (3, 20, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1443#ccnl-del:28/marzo:1958/part:v: number in the line
theorem par_jump_d285a0c6aece : JumpDefect [(1, 1), (53, 53), (63, 64)]
    [(0, 1, 53), (1, 53, 63)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1443#ccnl-del:28/marzo:1958/part:v: number in the line
theorem par_jump_d4c60341d709 : JumpDefect [(1, 1), (26, 26)]
    [(0, 1, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/1443#ccnl-del:28/marzo:1958/part:v: number in the line, outer and inner list
theorem par_jump_8f7d253701c4 : JumpDefect [(1, 1), (7, 7), (17, 17), (25, 25), (38, 38), (40, 40)]
    [(0, 1, 7), (1, 7, 17), (2, 17, 25), (3, 25, 38), (4, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/46#art:1: number in the line
theorem par_jump_41282b7f20cb : JumpDefect [(1, 1), (59, 59)]
    [(0, 1, 59)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1960/75#art:1: number in the line
theorem par_jump_7be2f922f680 : JumpDefect [(10, 10), (17, 17)]
    [(0, 10, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/1161#art:1: number in the line
theorem par_jump_61ccf9de4c9b : JumpDefect [(1, 2), (4, 8), (11, 14)]
    [(1, 2, 4), (6, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/1161#art:1: number in the line
theorem par_jump_636177bb447d : JumpDefect [(1, 2), (4, 8), (11, 11)]
    [(1, 2, 4), (6, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/1161#art:1: number in the line, new heading
theorem par_jump_6fc1e7ba14c8 : JumpDefect [(1, 2), (4, 6), (8, 8), (10, 11), (14, 14)]
    [(1, 2, 4), (4, 6, 8), (5, 8, 10), (7, 11, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/155#accordo:7/maggio:1956/modificativo-del-ccnl:17/luglio:1951/art:3: outer and inner list
theorem par_jump_6669d7a08767 : JumpDefect [(1, 1), (3, 11)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1961/818#art:1: number in the line
theorem par_jump_b19f5b534bd3 : JumpDefect [(1, 1), (64, 64), (213, 213)]
    [(0, 1, 64), (1, 64, 213)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1471#art:1: new heading
theorem par_jump_f28d5bb4b5b7 : JumpDefect [(10, 10), (14, 15)]
    [(0, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/1541#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_102367fa4535 : JumpDefect [(21, 22), (24, 24)]
    [(1, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1962/242#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_0b3965458d6a : JumpDefect [(1, 4), (6, 15)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/1835#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_de80b26d2c5a : JumpDefect [(1, 10), (17, 18), (22, 23), (28, 36)]
    [(9, 10, 17), (11, 18, 22), (13, 23, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/1835#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_295bc9e645b6 : JumpDefect [(11, 16), (19, 21), (24, 27)]
    [(5, 16, 19), (8, 21, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/2198#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_1bdfe8681d0a : JumpDefect [(1, 11), (13, 32)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/610#art:1: number in the line
theorem par_jump_3e6560a28979 : JumpDefect [(1, 3), (11, 22)]
    [(2, 3, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/610#art:1: number in the line
theorem par_jump_922274497c0c : JumpDefect [(1, 3), (7, 8), (13, 23)]
    [(2, 3, 7), (4, 8, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/847#art:1: number in the line
theorem par_jump_41d1246c9dbb : JumpDefect [(1, 13), (15, 18)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/847#art:1: number in the line
theorem par_jump_188a36d10351 : JumpDefect [(1, 3), (5, 6), (9, 11), (13, 13), (19, 22)]
    [(2, 3, 5), (4, 6, 9), (7, 11, 13), (8, 13, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/847#art:1: number in the line
theorem par_jump_36d0ba2b2900 : JumpDefect [(1, 1), (7, 7), (11, 11), (13, 16)]
    [(0, 1, 7), (1, 7, 11), (2, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/883#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_267a7c682856 : JumpDefect [(10, 12), (32, 34)]
    [(2, 12, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1963/943#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_78c6e44dd57c : JumpDefect [(1, 12), (14, 24)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1244#art:1: number in the line
theorem par_jump_60fb128e5135 : JumpDefect [(1, 3), (5, 9), (11, 11), (13, 21)]
    [(2, 3, 5), (7, 9, 11), (8, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1244#art:1: number in the line
theorem par_jump_c421e9d2e012 : JumpDefect [(1, 2), (4, 11), (13, 21)]
    [(1, 2, 4), (9, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1305#art:1: new heading
theorem par_jump_81e98ffb958e : JumpDefect [(20, 21), (26, 27)]
    [(1, 21, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1616#art:1: number in the line
theorem par_jump_b8df4c2b6b3d : JumpDefect [(418, 418), (546, 546), (642, 642), (661, 661), (669, 669), (907, 907)]
    [(0, 418, 546), (1, 546, 642), (2, 642, 661), (3, 661, 669), (4, 669, 907)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/1617#art:4: number in the line
theorem par_jump_cbad1aee9167 : JumpDefect [(1, 1), (4, 4), (6, 8)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/798#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_ef84ea198ecb : JumpDefect [(1, 4), (23, 29)]
    [(3, 4, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/798#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_ba25665c3618 : JumpDefect [(1, 5), (21, 24)]
    [(4, 5, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/896#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_1a56e89bc605 : JumpDefect [(21, 22), (29, 33)]
    [(1, 22, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1964/92#art:1: number in the line
theorem par_jump_e99778a6545b : JumpDefect [(67, 67), (112, 112), (177, 177)]
    [(0, 67, 112), (1, 112, 177)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1965/353#art:1: number in the line (+ 2 more, also read wrongly)
theorem par_jump_20c6bc129b94 : JumpDefect [(1, 1), (3, 4), (6, 6)]
    [(0, 1, 3), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/132#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_0f3066df702e : JumpDefect [(37, 39), (62, 64)]
    [(2, 39, 62)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/33#art:1: new heading
theorem par_jump_43a06e1690eb : JumpDefect [(1, 4), (22, 27)]
    [(3, 4, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1966/994#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_35f7f7fe8418 : JumpDefect [(1, 20), (22, 27)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/1137#art:1: number in the line (+ 8 more, also read wrongly)
theorem par_jump_0c33326208cf : JumpDefect [(1, 1), (8, 8), (10, 12), (21, 24)]
    [(0, 1, 8), (1, 8, 10), (4, 12, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/1137#art:1: number in the line (+ 4 more, also read wrongly)
theorem par_jump_e81f23b370b3 : JumpDefect [(2, 5), (7, 7), (9, 9), (13, 18), (20, 20), (25, 25)]
    [(3, 5, 7), (4, 7, 9), (5, 9, 13), (11, 18, 20), (12, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/610#art:1: new heading (+ 1 more, also read wrongly)
theorem par_jump_ccd1d2f6019d : JumpDefect [(21, 21), (26, 27)]
    [(0, 21, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1967/915#art:1: number in the line
theorem par_jump_d45530270d8e : JumpDefect [(1, 27), (29, 32)]
    [(26, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/1017#art:1: number in the line, items between (+ 1 more, also read wrongly)
theorem par_jump_b674847e18a4 : JumpDefect [(2, 5), (7, 7), (9, 9), (14, 18), (20, 20), (25, 25)]
    [(3, 5, 7), (4, 7, 9), (5, 9, 14), (10, 18, 20), (11, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1968/742#art:1: number in the line
theorem par_jump_03957d3f024c : JumpDefect [(4, 4), (20, 20)]
    [(0, 4, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/982#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_83cdcdd5c39a : JumpDefect [(1, 9), (11, 19)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/1005#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_cb4d9d9a0083 : JumpDefect [(26, 26), (32, 32)]
    [(0, 26, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/1029#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_b24886f1e28b : JumpDefect [(2, 5), (7, 7), (13, 14), (16, 18), (20, 20), (25, 25)]
    [(3, 5, 7), (4, 7, 13), (6, 14, 16), (9, 18, 20), (10, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/1029#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_a1b5fc60dd98 : JumpDefect [(1, 1), (5, 6), (8, 9)]
    [(0, 1, 5), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/1102#art:1: number in the line, items between
theorem par_jump_978ba7a2120b : JumpDefect [(7, 9), (11, 11), (15, 17), (19, 19), (23, 25)]
    [(2, 9, 11), (3, 11, 15), (6, 17, 19), (7, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/217#pre~2: number in the line
theorem par_jump_2f82ef66380d : JumpDefect [(1, 2), (4, 5), (7, 8)]
    [(1, 2, 4), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/273#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_53603af46415 : JumpDefect [(1, 7), (9, 9), (11, 13)]
    [(6, 7, 9), (7, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/398#art:1: number in the line, items between
theorem par_jump_5f93af40d096 : JumpDefect [(1, 3), (7, 7), (12, 32)]
    [(2, 3, 7), (3, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/398#art:1: number in the line
theorem par_jump_0d95c461f049 : JumpDefect [(1, 3), (7, 7), (12, 36)]
    [(2, 3, 7), (3, 7, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/424#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_958231add2f7 : JumpDefect [(1, 1), (8, 8), (10, 12), (21, 23)]
    [(0, 1, 8), (1, 8, 10), (4, 12, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/424#art:1: number in the line, items between (+ 1 more, also read wrongly)
theorem par_jump_1458c8b63abf : JumpDefect [(2, 5), (7, 7), (9, 9), (14, 18), (20, 20), (24, 25)]
    [(3, 5, 7), (4, 7, 9), (5, 9, 14), (10, 18, 20), (11, 20, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1969/772#art:1: number in the line
theorem par_jump_8c7bd921a394 : JumpDefect [(1, 13), (15, 34)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/395#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f2a08beefdc8 : JumpDefect [(1, 8), (10, 12), (14, 15), (17, 17), (19, 22)]
    [(7, 8, 10), (10, 12, 14), (12, 15, 17), (13, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/395#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_97b99206705d : JumpDefect [(1, 8), (10, 14), (16, 16), (18, 22)]
    [(7, 8, 10), (12, 14, 16), (13, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/397#art:1: number in the line
theorem par_jump_ab8aee6ad8bd : JumpDefect [(1, 4), (6, 8), (10, 11)]
    [(3, 4, 6), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/543#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0c264e8aafed : JumpDefect [(3, 5), (7, 7), (9, 9), (13, 18), (20, 20), (25, 25)]
    [(2, 5, 7), (3, 7, 9), (4, 9, 13), (10, 18, 20), (11, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/726#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f3f788baf02b : JumpDefect [(1, 29), (31, 36)]
    [(28, 29, 31)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1970/773#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_0e7db9b29bb5 : JumpDefect [(1, 5), (7, 17)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/1148#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_17869a3ce547 : JumpDefect [(1, 15), (20, 23)]
    [(14, 15, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/660#art:1: number in the line
theorem par_jump_4cb1bda85e72 : JumpDefect [(1, 1), (4, 4), (7, 12), (21, 24)]
    [(0, 1, 4), (1, 4, 7), (7, 12, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/660#art:1: number in the line, items between
theorem par_jump_78e021a4df7b : JumpDefect [(2, 3), (5, 6), (14, 20), (25, 25)]
    [(1, 3, 5), (3, 6, 14), (10, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/763#art:1: number in the line
theorem par_jump_d7707d92cc91 : JumpDefect [(1, 2), (7, 8), (10, 12), (21, 24)]
    [(1, 2, 7), (3, 8, 10), (6, 12, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1971/763#art:1: number in the line
theorem par_jump_83cf1dc3beb2 : JumpDefect [(1, 4), (7, 7), (10, 14)]
    [(3, 4, 7), (4, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1972/431#art:1: number in the line
theorem par_jump_b61368d9988f : JumpDefect [(1, 1), (3, 25)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1973/543#modifiche: number in the line
theorem par_jump_21911616429a : JumpDefect [(1, 120), (122, 125)]
    [(119, 120, 122)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1973/543#art:2: number in the line
theorem par_jump_2c83f526a152 : JumpDefect [(1, 1), (22, 22), (24, 24), (26, 26), (36, 36), (50, 50)]
    [(0, 1, 22), (1, 22, 24), (2, 24, 26), (3, 26, 36), (4, 36, 50)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1974/501#art:1: number in the line
theorem par_jump_c317962e74c3 : JumpDefect [(1, 58), (60, 67)]
    [(57, 58, 60)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1974/753#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_792fbe764684 : JumpDefect [(1, 7), (9, 23)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1974/753#art:1: number in the line
theorem par_jump_065ec994529f : JumpDefect [(1, 10), (12, 26)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1975/474#art:3: number in the line (+ 1 more, also read wrongly)
theorem par_jump_8def79306e71 : JumpDefect [(1, 8), (10, 14)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1977/784#art:1: broken line
theorem par_jump_ad4a277ca7c8 : JumpDefect [(1, 7), (517, 517)]
    [(6, 7, 517)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/518#art:1: number in the line
theorem par_jump_fc9d02993cce : JumpDefect [(1, 4), (7, 7), (10, 12), (14, 15), (18, 18), (20, 25)]
    [(3, 4, 7), (4, 7, 10), (7, 12, 14), (9, 15, 18), (10, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/518#art:1: number in the line
theorem par_jump_be646027c9a6 : JumpDefect [(5, 6), (8, 9), (13, 13), (16, 17), (19, 19), (26, 26)]
    [(1, 6, 8), (3, 9, 13), (4, 13, 16), (6, 17, 19), (7, 19, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1978/728#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_cd5db1f1f627 : JumpDefect [(1, 4), (7, 7), (10, 12), (14, 16), (18, 18), (20, 25)]
    [(3, 4, 7), (4, 7, 10), (7, 12, 14), (10, 16, 18), (11, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1978/728#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_e3bba94d0fe3 : JumpDefect [(5, 6), (8, 9), (13, 13), (17, 17), (19, 19), (26, 26)]
    [(1, 6, 8), (3, 9, 13), (4, 13, 17), (5, 17, 19), (6, 19, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1978/748#art:1: number in the line, items between
theorem par_jump_6372d7347bc7 : JumpDefect [(1, 4), (7, 8), (10, 12), (14, 15), (18, 18), (20, 25)]
    [(3, 4, 7), (5, 8, 10), (8, 12, 14), (10, 15, 18), (11, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1978/748#art:1: number in the line
theorem par_jump_3e9c9b767f7e : JumpDefect [(1, 5), (7, 21), (23, 24)]
    [(4, 5, 7), (19, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_ed922e573d29 : JumpDefect [(1, 9), (13, 13), (20, 22)]
    [(8, 9, 13), (9, 13, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_b56c1ad90197 : JumpDefect [(1, 9), (19, 19), (21, 21)]
    [(8, 9, 19), (9, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_9778a342d42d : JumpDefect [(1, 9), (12, 12), (18, 18), (21, 21)]
    [(8, 9, 12), (9, 12, 18), (10, 18, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_5d217bf64208 : JumpDefect [(1, 10), (13, 13), (16, 16), (18, 18)]
    [(9, 10, 13), (10, 13, 16), (11, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_d53ff91f9564 : JumpDefect [(1, 9), (12, 12), (15, 15)]
    [(8, 9, 12), (9, 12, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_180902dfac76 : JumpDefect [(1, 9), (12, 12), (15, 15), (19, 19), (22, 23)]
    [(8, 9, 12), (9, 12, 15), (10, 15, 19), (11, 19, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line, items between
theorem par_jump_250dbd932300 : JumpDefect [(1, 9), (11, 11), (15, 15), (20, 20)]
    [(8, 9, 11), (9, 11, 15), (10, 15, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: outer and inner list, number in the line
theorem par_jump_0850488cb555 : JumpDefect [(1, 9), (14, 14), (19, 20), (23, 23)]
    [(8, 9, 14), (9, 14, 19), (11, 20, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_31f59617a01f : JumpDefect [(1, 10), (20, 21)]
    [(9, 10, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/637#art:1: number in the line
theorem par_jump_d234719564b4 : JumpDefect [(11, 12), (14, 15)]
    [(1, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/717#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_f7dbfd826a7e : JumpDefect [(1, 1), (5, 8), (10, 12), (21, 24)]
    [(0, 1, 5), (4, 8, 10), (7, 12, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/802#art:2: number in the line
theorem par_jump_bcb27b8dab14 : JumpDefect [(1, 1), (5, 8), (10, 12), (19, 19), (21, 24)]
    [(0, 1, 5), (4, 8, 10), (7, 12, 19), (8, 19, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/802#art:2: number in the line, items between (+ 1 more, also read wrongly)
theorem par_jump_0d51e3dce27e : JumpDefect [(2, 4), (9, 9), (14, 18), (20, 20), (25, 25)]
    [(2, 4, 9), (3, 9, 14), (8, 18, 20), (9, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1979/947#art:1: number in the line
theorem par_jump_9e748751c937 : JumpDefect [(1, 11), (13, 27)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/661#art:2: number in the line (+ 15 more, also read wrongly)
theorem par_jump_846ff7f3b58e : JumpDefect [(1, 1), (5, 5), (7, 10), (12, 27)]
    [(0, 1, 5), (1, 5, 7), (5, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/674#art:1: number in the line (+ 16 more, also read wrongly)
theorem par_jump_cad959131d3e : JumpDefect [(2, 4), (6, 6), (11, 11)]
    [(2, 4, 6), (3, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/199#art:1: number in the line
theorem par_jump_a40d39c9a245 : JumpDefect [(5, 5), (9, 9), (25, 25), (40, 40), (65, 65)]
    [(0, 5, 9), (1, 9, 25), (2, 25, 40), (3, 40, 65)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/382#art:13: number in the line (+ 1 more, also read wrongly)
theorem par_jump_39a496c13214 : JumpDefect [(1, 2), (4, 13)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/661#art:2: number in the line (+ 1 more, also read wrongly)
theorem par_jump_4f695a15ffe3 : JumpDefect [(2, 3), (6, 6), (11, 11)]
    [(1, 3, 6), (2, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/675#art:1: number in the line
theorem par_jump_6035c43d0cf4 : JumpDefect [(1, 1), (4, 5), (7, 10), (12, 27)]
    [(0, 1, 4), (2, 5, 7), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/678#art:2: number in the line
theorem par_jump_83ccf569942e : JumpDefect [(5, 5), (7, 10), (12, 17), (19, 27)]
    [(0, 5, 7), (4, 10, 12), (10, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/684#art:1: number in the line
theorem par_jump_19d341287d00 : JumpDefect [(1, 1), (5, 5), (7, 7), (9, 10), (12, 27)]
    [(0, 1, 5), (1, 5, 7), (2, 7, 9), (4, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/685#art:1: number in the line
theorem par_jump_58390908407f : JumpDefect [(1, 1), (5, 10), (12, 27)]
    [(0, 1, 5), (6, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/685#art:1: number in the line
theorem par_jump_8c5cdcff4ddf : JumpDefect [(2, 4), (11, 11)]
    [(2, 4, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1980/774#art:2: number in the line
theorem par_jump_497c12b320da : JumpDefect [(1, 8), (11, 19)]
    [(7, 8, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1981/1103#art:1: number in the line
theorem par_jump_f5c107d50f57 : JumpDefect [(1, 3), (5, 5), (9, 9)]
    [(2, 3, 5), (3, 5, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1981/1103#art:1: number in the line
theorem par_jump_b92e5ebab2e6 : JumpDefect [(4, 4), (6, 8), (10, 27)]
    [(0, 4, 6), (3, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1981/904#art:1: number in the line
theorem par_jump_d8540f3e8330 : JumpDefect [(1, 19), (23, 23)]
    [(18, 19, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/1078#art:1: number in the line
theorem par_jump_f067134895f3 : JumpDefect [(1, 14), (16, 36)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line (+ 3 more, also read wrongly)
theorem par_jump_fc5dad7b173a : JumpDefect [(1, 2), (6, 9)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line (+ 1 more, also read wrongly)
theorem par_jump_044f5fd5cae0 : JumpDefect [(1, 2), (6, 13)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line
theorem par_jump_0f1f973e46ef : JumpDefect [(1, 1), (3, 3), (6, 10)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line
theorem par_jump_7bbdfd700286 : JumpDefect [(1, 1), (5, 8)]
    [(0, 1, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line
theorem par_jump_af34a48b27fd : JumpDefect [(1, 2), (6, 6), (8, 10)]
    [(1, 2, 6), (2, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line
theorem par_jump_994434f9d3ba : JumpDefect [(1, 2), (6, 11)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1984/27#modifiche-integrazioni-regolamento-esecuzione-della:l-25/novembre:1971n-1096/tavola:d:
--   number in the line
theorem par_jump_5b6da9d3b80c : JumpDefect [(1, 1), (6, 10)]
    [(0, 1, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1986/783#art:1: number in the line
theorem par_jump_2363609df107 : JumpDefect [(24, 24), (29, 29)]
    [(0, 24, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1986/812#art:1: number in the line
theorem par_jump_37ab65109edf : JumpDefect [(1, 36), (38, 50)]
    [(35, 36, 38)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1986/985#art:1: number in the line
theorem par_jump_f450683fa492 : JumpDefect [(1, 1), (5, 5), (7, 8), (10, 15), (21, 24)]
    [(0, 1, 5), (1, 5, 7), (3, 8, 10), (9, 15, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1986/985#art:1: number in the line
theorem par_jump_f0c92cc05425 : JumpDefect [(2, 4), (9, 9), (16, 18), (20, 20), (25, 25)]
    [(2, 4, 9), (3, 9, 16), (6, 18, 20), (7, 20, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1988/255#accordo-collettivo-nazionale-disciplina-rapporti-con:i/art:10: number in the line, broken
--   line
theorem par_jump_6ddee7881788 : JumpDefect [(1, 4), (6, 6), (11, 11)]
    [(3, 4, 6), (4, 6, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1989/94#accordo-collettivo-nazionale-per:i/art:13: number in the line
theorem par_jump_80f6ae2ab620 : JumpDefect [(1, 14), (16, 19)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1990/72#regolamento: number in the line
theorem par_jump_dcb63ad93232 : JumpDefect [(1, 6), (8, 24)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1993/132#art:1: number in the line
theorem par_jump_fd0fbf686c8f : JumpDefect [(6, 6), (8, 8)]
    [(0, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1993/412#art:7: number in the line
theorem par_jump_f86a2c70e5bc : JumpDefect [(4, 6), (9, 9)]
    [(2, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1995/473#art:1: items between
theorem par_jump_5602dd8b0b25 : JumpDefect [(2, 4), (17, 17)]
    [(2, 4, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1996/613#accordo-collettivo-per-la-disciplina-dei-rapporti-con:i/medici:di/pediatria:dil/art:13:
--   outer and inner list, number in the line
theorem par_jump_180a351ea9ee : JumpDefect [(1, 6), (12, 12), (14, 18)]
    [(5, 6, 12), (6, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1996/613#accordo-collettivo-per-la-disciplina-dei-rapporti-con:i/medici:di/pediatria:dil/art:26:
--   number in the line
theorem par_jump_8cbc906d1f40 : JumpDefect [(1, 6), (8, 10)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1996/693#art:5: items between
theorem par_jump_8186836174c1 : JumpDefect [(3, 3), (14, 15)]
    [(0, 3, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1997/268#art:1: items between
theorem par_jump_2649d268aa2d : JumpDefect [(2, 3), (9, 10)]
    [(1, 3, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1997/441#art:1: broken line
theorem par_jump_eb901295ea8f : JumpDefect [(2, 4), (81, 81)]
    [(2, 4, 81)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1998/424#art:1: new heading
theorem par_jump_71975ef55624 : JumpDefect [(2, 4), (8, 9)]
    [(2, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1998/458#accordo-collettivo-nazionale-rapporti-con-biologi-chimici-e-psicologi-ambulatoriali-allegato-b:
--   number in the line
theorem par_jump_633d1a8f6e3e : JumpDefect [(1, 34), (36, 38), (40, 40)]
    [(33, 34, 36), (36, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/1998/458#accordo-collettivo-nazionale-rapporti-con-biologi-chimici-e-psicologi-ambulatoriali-allegato:c:
--   number in the line
theorem par_jump_e65712d02a4f : JumpDefect [(1, 1), (6, 6), (10, 11)]
    [(0, 1, 6), (1, 6, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/65#art:14: number in the line
theorem par_jump_b798ce7c60a7 : JumpDefect [(1, 1), (3, 3), (5, 8)]
    [(0, 1, 3), (1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/270#accordo-collettivo-nazionale-medici:di~2: number in the line
theorem par_jump_ae8517e82156 : JumpDefect [(3, 3), (10, 13)]
    [(0, 3, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/270#accordo-collettivo-nazionale-medici:di/art:19~2: number in the line
theorem par_jump_ebc9d871fc12 : JumpDefect [(1, 11), (13, 15)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/270#accordo-collettivo-nazionale-medici:di/art:23~2: number in the line (+ 1 more, also read
--   wrongly)
theorem par_jump_d8908b39938b : JumpDefect [(1, 10), (12, 13)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/270#accordo-collettivo-nazionale-medici:di/art:49: number in the line
theorem par_jump_68576e83a8c5 : JumpDefect [(1, 15), (17, 17)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/271#accordo-medici-specialisti-ambulatoriali-allegato-a: number in the line
theorem par_jump_b4c5086d5f4e : JumpDefect [(1, 3), (5, 16)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/271#accordo-medici-specialisti-ambulatoriali-allegato-a: number in the line
theorem par_jump_1500ac2b4ecd : JumpDefect [(1, 22), (24, 125)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/271#accordo-medici-specialisti-ambulatoriali-allegato-a: number in the line
theorem par_jump_1766cd10acd1 : JumpDefect [(1, 6), (8, 44), (46, 52)]
    [(5, 6, 8), (42, 44, 46)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/272#accordo-medici-pediatri-allegato-b: number in the line
theorem par_jump_3f1c9d159464 : JumpDefect [(1, 4), (6, 8), (10, 17)]
    [(3, 4, 6), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2000/272#art:17: number in the line
theorem par_jump_2faed720f396 : JumpDefect [(1, 10), (12, 14)]
    [(9, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2001/322#art:21: number in the line
theorem par_jump_2f78e82d0e2c : JumpDefect [(1, 3), (6, 9)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2001/461#art:1: broken line
theorem par_jump_b060a30071ba : JumpDefect [(2, 11), (165, 165)]
    [(9, 11, 165)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2002/293#art:1: items between
theorem par_jump_1157bce11334 : JumpDefect [(2, 11), (78, 78), (108, 108)]
    [(9, 11, 78), (10, 78, 108)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2007/18#regolamento: number in the line
theorem par_jump_e1156ab05901 : JumpDefect [(1, 9), (11, 17)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2007/18#art:1: number in the line
theorem par_jump_4cf32e725dee : JumpDefect [(1, 14), (16, 22), (26, 38)]
    [(13, 14, 16), (20, 22, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2007/18#art:29: number in the line
theorem par_jump_ab0136b09fff : JumpDefect [(1, 3), (6, 8)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2010/90#art:751: number in the line
theorem par_jump_93e80ff666dd : JumpDefect [(1, 44), (46, 55)]
    [(43, 44, 46)] := jumpDefect _ _ (by decide +kernel)
-- normativa/dpr/2013/157#art:1: number in the line
theorem par_jump_dc703a64370c : JumpDefect [(4, 9), (11, 11)]
    [(5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number (+ 7 more, also read wrongly)
theorem par_jump_3cf7f3c7b3e1 : JumpDefect [(1, 5), (99, 99)]
    [(4, 5, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number (+ 3 more, also read wrongly)
theorem par_jump_295c85945954 : JumpDefect [(1, 8), (99, 99)]
    [(7, 8, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number (+ 3 more, also read wrongly)
theorem par_jump_d9b27e0dd9cd : JumpDefect [(1, 4), (99, 99)]
    [(3, 4, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number (+ 2 more, also read wrongly)
theorem par_jump_b8d9afde7bfd : JumpDefect [(1, 6), (99, 99)]
    [(5, 6, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number
theorem par_jump_4d2855404081 : JumpDefect [(1, 10), (99, 99)]
    [(9, 10, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number
theorem par_jump_f5887d954cce : JumpDefect [(1, 14), (99, 99)]
    [(13, 14, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number (+ 3 more, also read wrongly)
theorem par_jump_d90384c7ee5f : JumpDefect [(1, 3), (99, 99)]
    [(2, 3, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: number in the line, not an item number
theorem par_jump_ad9938ed602a : JumpDefect [(1, 2), (4, 4), (99, 99)]
    [(1, 2, 4), (2, 4, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1974/348#accordo-allegato: not an item number
theorem par_jump_732f51f73f14 : JumpDefect [(1, 12), (99, 99)]
    [(11, 12, 99)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1976/174#codice-europeo-addenda:n1: not an item number
theorem par_jump_dd23bf6b0ddf : JumpDefect [(1, 3), (11, 14), (19, 26), (28, 40), (51, 52), (61, 64), (71, 73), (81, 84), (90, 90)]
    [(2, 3, 11), (6, 14, 19), (14, 26, 28), (27, 40, 51), (29, 52, 61), (33, 64, 71), (36, 73, 81), (40, 84, 90)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1977/486#convenzione-allegato:vi: number in the line
theorem par_jump_10cc47a6b395 : JumpDefect [(1, 2), (5, 27)]
    [(1, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:31~2: number in the line
theorem par_jump_3d4b27c8e887 : JumpDefect [(1, 1), (3, 3), (5, 5), (7, 7)]
    [(0, 1, 3), (1, 3, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:53~2: number in the line
theorem par_jump_f193dfd77944 : JumpDefect [(3, 4), (7, 10), (12, 12)]
    [(1, 4, 7), (5, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:54~2: number in the line
theorem par_jump_45b4e20027dd : JumpDefect [(1, 1), (3, 4), (9, 10)]
    [(0, 1, 3), (2, 4, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:56~2: number in the line
theorem par_jump_714a9e56bc8a : JumpDefect [(1, 1), (3, 5), (7, 8)]
    [(0, 1, 3), (3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:57~2: number in the line
theorem par_jump_58cdda5c4386 : JumpDefect [(2, 4), (6, 6), (9, 9)]
    [(2, 4, 6), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/260#art:64~2: number in the line
theorem par_jump_511a61903f40 : JumpDefect [(5, 5), (7, 7)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1978/49#art:1: items between
theorem par_jump_50635b081193 : JumpDefect [(2, 5), (13, 13), (16, 17)]
    [(3, 5, 13), (4, 13, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1980/887#atto-finale: number in the line
theorem par_jump_2d123a9fb62f : JumpDefect [(1, 20), (22, 24)]
    [(19, 20, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1988/313#art:2: number in the line
theorem par_jump_64d77977d698 : JumpDefect [(1, 1), (3, 11), (13, 16), (18, 19)]
    [(0, 1, 3), (9, 11, 13), (13, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1988/330#art:24: broken line
theorem par_jump_144b734012dd : JumpDefect [(1, 1), (282, 282)]
    [(0, 1, 282)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1988/330#art:68: broken line
theorem par_jump_13ec68f372d6 : JumpDefect [(1, 1), (559, 559)]
    [(0, 1, 559)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1988/393#atto-finale: outer and inner list
theorem par_jump_37d61897f52a : JumpDefect [(1, 8), (12, 18)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1988/393#atto-finale: outer and inner list
theorem par_jump_ed93efcb8f5a : JumpDefect [(1, 4), (19, 19)]
    [(3, 4, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1989/185#art:1: new heading
theorem par_jump_a542b8a731de : JumpDefect [(2, 7), (35, 35)]
    [(5, 7, 35)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1989/189#raccomandazione: number in the line
theorem par_jump_86d505294b1a : JumpDefect [(1, 1), (3, 4), (8, 10), (15, 18), (20, 20)]
    [(0, 1, 3), (2, 4, 8), (5, 10, 15), (9, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1990/232#art:2: items between
theorem par_jump_1dae958a86ac : JumpDefect [(2, 2), (18, 20)]
    [(0, 2, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1990/328#art:12: number in the line
theorem par_jump_38287b7a934a : JumpDefect [(1, 9), (11, 14)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1990/348#art:1: number in the line
theorem par_jump_0d2d42067d1f : JumpDefect [(2, 5), (7, 9)]
    [(3, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/26#statuto: number in the line
theorem par_jump_8cb7cbab970a : JumpDefect [(1, 23), (25, 25)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/454#atto-finale: number in the line
theorem par_jump_35c0c1a9f520 : JumpDefect [(1, 1), (3, 5), (7, 26), (28, 33)]
    [(0, 1, 3), (3, 5, 7), (23, 26, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/454#trattato-art-g: outer and inner list, number in the line
theorem par_jump_f4a528e1d82d : JumpDefect [(1, 4), (16, 28), (30, 32), (34, 76), (78, 86)]
    [(3, 4, 16), (16, 28, 30), (19, 32, 34), (62, 76, 78)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/454#trattato-art-h: number in the line
theorem par_jump_ed7346c9b59a : JumpDefect [(1, 18), (20, 21)]
    [(17, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/454#trattato-art:i: number in the line
theorem par_jump_70f08db5a2de : JumpDefect [(1, 22), (24, 29)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/500#tabelle: number in the line
theorem par_jump_985038478beb : JumpDefect [(1, 15), (17, 22), (24, 26)]
    [(14, 15, 17), (20, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/500#tabelle: number in the line
theorem par_jump_4aa4a24a3287 : JumpDefect [(1, 1), (3, 11), (13, 13), (15, 15), (18, 19)]
    [(0, 1, 3), (9, 11, 13), (10, 13, 15), (11, 15, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/500#tabelle:2: number in the line
theorem par_jump_9ae67720f46d : JumpDefect [(20, 21), (23, 23)]
    [(1, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/501#art:12: number in the line
theorem par_jump_cf27fafacd68 : JumpDefect [(4, 5), (8, 8)]
    [(1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1992/58#art:3: number in the line
theorem par_jump_2f508c4419c3 : JumpDefect [(4, 5), (8, 9)]
    [(1, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1993/306#art:14: number in the line
theorem par_jump_c2ea30ec83b7 : JumpDefect [(1, 1), (5, 8), (20, 20)]
    [(0, 1, 5), (4, 8, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1993/340#convenzione-annesso:vi/art:10: outer and inner list
theorem par_jump_4a704257f4bc : JumpDefect [(1, 8), (12, 19)]
    [(7, 8, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/220#tabelle: number in the line (+ 1 more, also read wrongly)
theorem par_jump_b0bc9dd94ec5 : JumpDefect [(1, 22), (24, 26)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/146#art:57: broken line
theorem par_jump_8e4e92838a82 : JumpDefect [(5, 5), (12, 12)]
    [(0, 5, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/640#convenzione-appendice:i: number in the line
theorem par_jump_d1efa6c26a00 : JumpDefect [(1, 6), (8, 14), (17, 17)]
    [(5, 6, 8), (12, 14, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/640#convenzione-appendice:vii: number in the line
theorem par_jump_bfcc55c47c78 : JumpDefect [(1, 6), (8, 18)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#atto-finale-dichiarazioni: outer and inner list
theorem par_jump_f0cb9ddaf251 : JumpDefect [(1, 2), (11, 17)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#atto-finale-dichiarazioni: outer and inner list, number in the line
theorem par_jump_05726165a912 : JumpDefect [(1, 3), (18, 24), (26, 47)]
    [(2, 3, 18), (9, 24, 26)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#atto-finale-dichiarazioni: outer and inner list
theorem par_jump_b92dd65acc54 : JumpDefect [(1, 2), (48, 50)]
    [(1, 2, 48)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1994/686#atto-allegato:vi: outer and inner list
theorem par_jump_8bc33dbd835b : JumpDefect [(1, 6), (9, 10)]
    [(5, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/300#art:9: number in the line
theorem par_jump_1ee6b2b34e26 : JumpDefect [(3, 5), (7, 7)]
    [(2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/308#convenzione-allegato:5: number in the line
theorem par_jump_276722c183ad : JumpDefect [(1, 23), (25, 62)]
    [(22, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/308#convenzione-allegato:6: number in the line
theorem par_jump_17e279d65533 : JumpDefect [(1, 5), (7, 8), (10, 11)]
    [(4, 5, 7), (6, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/308#art:11~2: number in the line
theorem par_jump_e1dc0856d5b9 : JumpDefect [(2, 4), (6, 10)]
    [(2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/496#convenzione-annesso: number in the line
theorem par_jump_624a5479790b : JumpDefect [(1, 3), (7, 7), (9, 12)]
    [(2, 3, 7), (3, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1995/496#convenzione-annesso:2: number in the line
theorem par_jump_548112675df9 : JumpDefect [(1, 4), (6, 23), (25, 70)]
    [(3, 4, 6), (21, 23, 25)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1996/61#art:32~2: number in the line
theorem par_jump_fbc25643c192 : JumpDefect [(1, 17), (19, 22), (24, 24)]
    [(16, 17, 19), (20, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/266#art:15: broken line
theorem par_jump_1880e4647a25 : JumpDefect [(6, 6), (847, 847)]
    [(0, 6, 847)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_be273f84d101 : JumpDefect [(1, 3), (6, 16)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_280bed1dfc2c : JumpDefect [(1, 3), (19, 20)]
    [(2, 3, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_bc940031f202 : JumpDefect [(1, 2), (38, 52)]
    [(1, 2, 38)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_1c1988f235e5 : JumpDefect [(1, 3), (61, 66)]
    [(2, 3, 61)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_ea8cf5bfbf8a : JumpDefect [(1, 3), (67, 67)]
    [(2, 3, 67)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_e475bfe8bd3d : JumpDefect [(1, 3), (68, 68)]
    [(2, 3, 68)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list, number in the line
theorem par_jump_ea9e4609c328 : JumpDefect [(1, 3), (69, 70), (72, 74)]
    [(2, 3, 69), (4, 70, 72)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_4f0262600be4 : JumpDefect [(1, 4), (80, 80)]
    [(3, 4, 80)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/316#accordo: outer and inner list
theorem par_jump_a1693d79d151 : JumpDefect [(1, 2), (81, 81)]
    [(1, 2, 81)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/359#art:2: number in the line
theorem par_jump_112db9b3da97 : JumpDefect [(1, 5), (7, 18)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/415#allegati: outer and inner list
theorem par_jump_dc5483d88f00 : JumpDefect [(1, 4), (8, 8)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/415#allegati: outer and inner list
theorem par_jump_20848b160b37 : JumpDefect [(1, 9), (12, 12)]
    [(8, 9, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/415#allegati: outer and inner list
theorem par_jump_8f912745fb09 : JumpDefect [(1, 5), (14, 14)]
    [(4, 5, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1997/415#atto-finale: number in the line
theorem par_jump_6809cbce85ba : JumpDefect [(1, 8), (10, 22)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/289#tabelle-tabella-f: number in the line (+ 1 more, also read wrongly)
theorem par_jump_4bfc65712d1d : JumpDefect [(1, 22), (24, 27)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1998/153#art:1: another series
theorem par_jump_36a5ce5b5562 : JumpDefect [(2, 2), (41, 43)]
    [(0, 2, 41)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1998/209#art:2~2: outer and inner list, number in the line
theorem par_jump_21d54abdf16e : JumpDefect [(1, 4), (16, 27), (29, 59)]
    [(3, 4, 16), (15, 27, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1999/102#regolamento-formulari: number in the line
theorem par_jump_885ce7a7c2c0 : JumpDefect [(1, 7), (9, 16)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1999/102#art:4: number in the line
theorem par_jump_09cc1eb2d494 : JumpDefect [(1, 3), (6, 7)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1999/232#art:19: number in the line
theorem par_jump_a0cf3a8f9d6a : JumpDefect [(1, 3), (5, 11)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1999/26#atti-finali: number in the line
theorem par_jump_c1863d29cf1b : JumpDefect [(1, 35), (37, 46), (48, 51), (53, 69)]
    [(34, 35, 37), (44, 46, 48), (48, 51, 53)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/1999/482#art:4: number in the line
theorem par_jump_b14a0f7d3db2 : JumpDefect [(9, 9), (11, 12)]
    [(0, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2000/322#scambio:di/note: number in the line
theorem par_jump_cbe8cffe1ca2 : JumpDefect [(1, 8), (10, 16)]
    [(7, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2000/328#art:29: number in the line
theorem par_jump_3d1f3882d3b4 : JumpDefect [(2, 10), (12, 28)]
    [(8, 10, 12)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2000/342#art:49: items between
theorem par_jump_3ce000c322c0 : JumpDefect [(1, 114), (120, 121)]
    [(113, 114, 120)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2000/388#art:114: number in the line
theorem par_jump_072e252cf966 : JumpDefect [(5, 5), (7, 28)]
    [(0, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/102#art:1~2: outer and inner list
theorem par_jump_fcaafc32919c : JumpDefect [(1, 4), (21, 23)]
    [(3, 4, 21)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/102#art:1~2: outer and inner list
theorem par_jump_c149f28c8073 : JumpDefect [(1, 8), (24, 24)]
    [(7, 8, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/102#art:3~2: number in the line
theorem par_jump_ed6813c17814 : JumpDefect [(1, 14), (16, 16), (18, 25)]
    [(13, 14, 16), (14, 16, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/277#art:3: broken line
theorem par_jump_f0be92ea1413 : JumpDefect [(2, 12), (54, 54)]
    [(10, 12, 54)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/289#tabelle-tabella-f: new heading
theorem par_jump_9f2a8d98d6ff : JumpDefect [(1, 4), (6, 14), (16, 17), (19, 19)]
    [(3, 4, 6), (12, 14, 16), (14, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/289#tabelle-tabella:f2: new heading
theorem par_jump_8b1af080a377 : JumpDefect [(21, 21), (23, 27)]
    [(0, 21, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2002/289#art:20: number in the line
theorem par_jump_446f955e7f61 : JumpDefect [(4, 4), (6, 6)]
    [(0, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2005/23#art:2: number in the line
theorem par_jump_68d7002eb790 : JumpDefect [(1, 2), (4, 4), (6, 10)]
    [(1, 2, 4), (2, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2005/57#protocolli-e-allegati-sommario: number in the line
theorem par_jump_76b7dc337158 : JumpDefect [(1, 1), (3, 5), (7, 22), (24, 36)]
    [(0, 1, 3), (3, 5, 7), (19, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2005/57#dichiarazioni:3: number in the line
theorem par_jump_53e2771f5c50 : JumpDefect [(13, 17), (23, 30)]
    [(4, 17, 23)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2005/57#dichiarazioni:4: outer and inner list
theorem par_jump_594959b851fe : JumpDefect [(1, 3), (41, 49)]
    [(2, 3, 41)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/122#accordo-atto-finale: number in the line
theorem par_jump_648dfe5b7fd7 : JumpDefect [(1, 2), (5, 5), (7, 10)]
    [(1, 2, 5), (2, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/122#art:7: number in the line
theorem par_jump_c345cbb909ee : JumpDefect [(1, 3), (5, 6), (8, 8), (10, 12)]
    [(2, 3, 5), (4, 6, 8), (5, 8, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/125#protocollo-annesso:v: number in the line
theorem par_jump_2d4de869e5a2 : JumpDefect [(1, 63), (65, 67), (69, 76)]
    [(62, 63, 65), (65, 67, 69)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/146#art:18: number in the line
theorem par_jump_cc33c5ca2c69 : JumpDefect [(1, 28), (30, 30)]
    [(27, 28, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/16#atto-allegato:vi: outer and inner list
theorem par_jump_2bc6922eddcb : JumpDefect [(1, 2), (4, 4), (7, 10)]
    [(1, 2, 4), (2, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/16#protocollo-allegato:vi: outer and inner list
theorem par_jump_3a88d48ec7e5 : JumpDefect [(1, 4), (7, 10)]
    [(3, 4, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/16#atto-allegato:vii: outer and inner list (+ 1 more, also read wrongly)
theorem par_jump_530237f5c564 : JumpDefect [(1, 4), (8, 9)]
    [(3, 4, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2006/94#art:1: outer and inner list
theorem par_jump_aecaf53861d0 : JumpDefect [(1, 2), (15, 24)]
    [(1, 2, 15)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2007/215#art:1-2: number in the line
theorem par_jump_7847c013ebf6 : JumpDefect [(1, 4), (6, 12), (14, 15)]
    [(3, 4, 6), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2007/244#elenco:1: not an item number
theorem par_jump_9034accaf389 : JumpDefect [(2, 5), (8, 9), (11, 16)]
    [(3, 5, 8), (5, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2009/99#art:27: items between
theorem par_jump_9c2c8fb99f03 : JumpDefect [(2, 3), (78, 82)]
    [(1, 3, 78)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:20: outer and inner list
theorem par_jump_72ed84be26f4 : JumpDefect [(1, 9), (123, 123)]
    [(8, 9, 123)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/120#art:33: outer and inner list
theorem par_jump_feab8466b033 : JumpDefect [(1, 9), (187, 187)]
    [(8, 9, 187)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2010/220#tabelle: not an item number
theorem par_jump_323db706f911 : JumpDefect [(3, 5), (7, 9), (11, 14), (16, 19), (24, 24), (26, 26), (28, 29), (32, 32)]
    [(2, 5, 7), (5, 9, 11), (9, 14, 16), (13, 19, 24), (14, 24, 26), (15, 26, 28), (17, 29, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/174#art:1: number in the line
theorem par_jump_f300b0eab77a : JumpDefect [(1, 15), (17, 24)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/183#prospetto: not an item number
theorem par_jump_421a5e657032 : JumpDefect [(3, 4), (7, 9), (11, 11), (13, 14), (17, 19), (28, 29), (32, 32)]
    [(1, 4, 7), (4, 9, 11), (5, 11, 13), (7, 14, 17), (10, 19, 28), (12, 29, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/194#art:1: outer and inner list
theorem par_jump_f72584b7aad7 : JumpDefect [(1, 3), (8, 21)]
    [(2, 3, 8)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/194#art:1: outer and inner list
theorem par_jump_54d562a5ebbc : JumpDefect [(1, 3), (24, 25)]
    [(2, 3, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/194#art:1: outer and inner list
theorem par_jump_49fe84890ed4 : JumpDefect [(1, 3), (28, 29)]
    [(2, 3, 28)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/197#accordo: outer and inner list, number in the line
theorem par_jump_f4393d4a80ba : JumpDefect [(1, 2), (11, 17), (19, 22)]
    [(1, 2, 11), (8, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/197#accordo: outer and inner list
theorem par_jump_43e98ca2e09b : JumpDefect [(1, 8), (29, 29)]
    [(7, 8, 29)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/197#accordo: outer and inner list
theorem par_jump_96eb1fc6b433 : JumpDefect [(1, 2), (30, 31)]
    [(1, 2, 30)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/197#accordo: outer and inner list, number in the line
theorem par_jump_58a0e09908c4 : JumpDefect [(1, 6), (32, 33), (35, 50)]
    [(5, 6, 32), (7, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/197#accordo: outer and inner list
theorem par_jump_c19425465da3 : JumpDefect [(1, 4), (54, 54)]
    [(3, 4, 54)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2011/197#accordo: outer and inner list
theorem par_jump_81b33b8e5724 : JumpDefect [(1, 3), (55, 57)]
    [(2, 3, 55)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2012/17#atto-allegato:v: outer and inner list
theorem par_jump_e4796608684b : JumpDefect [(1, 2), (9, 10)]
    [(1, 2, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2012/228#tabelle-tabella-e: number in the line
theorem par_jump_32742c444d05 : JumpDefect [(1, 2), (4, 27)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2012/229#art:12: items between
theorem par_jump_883cd60c00ef : JumpDefect [(1, 20), (23, 40), (49, 90)]
    [(19, 20, 23), (37, 40, 49)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2012/7#art:1: number in the line
theorem par_jump_446a6fa3eea3 : JumpDefect [(1, 14), (16, 22)]
    [(13, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2012/7#art:9: number in the line
theorem par_jump_3dcda3adb622 : JumpDefect [(1, 2), (4, 7), (10, 10)]
    [(1, 2, 4), (5, 7, 10)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2013/148#art:12: number in the line, items between
theorem par_jump_e17f0d69dd13 : JumpDefect [(1, 4), (6, 20), (23, 23), (39, 46), (49, 90)]
    [(3, 4, 6), (18, 20, 23), (19, 23, 39), (27, 46, 49)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2013/97#art:8: number in the line
theorem par_jump_f5bc44fa6521 : JumpDefect [(1, 7), (9, 15)]
    [(6, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2014/161#art:3: number in the line
theorem par_jump_7394438eac0a : JumpDefect [(1, 5), (7, 8), (11, 14), (16, 16)]
    [(4, 5, 7), (6, 8, 11), (10, 14, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2014/191#art:12: number in the line
theorem par_jump_0d08ef84efef : JumpDefect [(1, 4), (6, 8), (13, 20), (39, 40), (49, 90)]
    [(3, 4, 6), (6, 8, 13), (14, 20, 39), (16, 40, 49)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2014/23#art:10: number in the line
theorem par_jump_5dd221fa7370 : JumpDefect [(1, 1), (4, 4), (6, 7)]
    [(0, 1, 4), (1, 4, 6)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2015/208#tabelle-tabella-e: not an item number
theorem par_jump_da69b8594d7f : JumpDefect [(1, 1), (3, 4), (7, 9), (11, 11), (13, 14), (16, 19), (21, 23), (28, 30), (32, 33)]
    [(0, 1, 3), (2, 4, 7), (5, 9, 11), (6, 11, 13), (8, 14, 16), (12, 19, 21), (15, 23, 28), (18, 30, 32)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2015/221#art:13: number in the line
theorem par_jump_32f0b1cb488a : JumpDefect [(2, 7), (9, 10)]
    [(5, 7, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/157#protocollo-memorandum: outer and inner list
theorem par_jump_bee393ca6d25 : JumpDefect [(1, 6), (16, 16)]
    [(5, 6, 16)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/157#protocollo-memorandum: outer and inner list
theorem par_jump_45c7d8003f31 : JumpDefect [(1, 6), (17, 17)]
    [(5, 6, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/157#protocollo-memorandum: outer and inner list
theorem par_jump_fe71bf8f6037 : JumpDefect [(1, 3), (18, 19)]
    [(2, 3, 18)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/157#protocollo-memorandum: outer and inner list
theorem par_jump_c7429f823e3b : JumpDefect [(1, 3), (22, 23)]
    [(2, 3, 22)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/163#art:2: number in the line
theorem par_jump_3924f0ea1bd7 : JumpDefect [(1, 5), (8, 12), (14, 18)]
    [(4, 5, 8), (9, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/232#art:13: number in the line
theorem par_jump_536b8d39ab6a : JumpDefect [(1, 4), (6, 8), (13, 20), (23, 23), (39, 40), (49, 90)]
    [(3, 4, 6), (6, 8, 13), (14, 20, 23), (15, 23, 39), (17, 40, 49)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2016/252#art:1: outer and inner list
theorem par_jump_e8f7bfb305ea : JumpDefect [(1, 2), (7, 12)]
    [(1, 2, 7)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2017/167#art:18: number in the line
theorem par_jump_d01e3e2ac876 : JumpDefect [(1, 8), (10, 15), (17, 18), (20, 22)]
    [(7, 8, 10), (13, 15, 17), (15, 18, 20)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2018/145#art:1: number in the line
theorem par_jump_3217e9d4ef78 : JumpDefect [(649, 649), (966, 966)]
    [(0, 649, 966)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2019/37#art:4: number in the line
theorem par_jump_6e569f26ecf9 : JumpDefect [(1, 36), (39, 42)]
    [(35, 36, 39)] := jumpDefect _ _ (by decide +kernel)
-- normativa/legge/2023/117#art:3-38: number in the line
theorem par_jump_be5a58ed13c9 : JumpDefect [(1, 11), (13, 18)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1932/1422#protocollo-allegato-a: number in the line
theorem par_jump_e4ca93de5f57 : JumpDefect [(1, 33), (35, 44)]
    [(32, 33, 35)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1932/1432#art:1: number in the line
theorem par_jump_11c5c725fafd : JumpDefect [(1, 2), (4, 60)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1933/96#art:1: number in the line
theorem par_jump_2bb2abad4409 : JumpDefect [(1, 45), (47, 96), (114, 117)]
    [(44, 45, 47), (94, 96, 114)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1934/1752#art:1: number in the line
theorem par_jump_a10730b03f72 : JumpDefect [(1, 15), (17, 192)]
    [(14, 15, 17)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1934/949#art:1: number in the line
theorem par_jump_fbed3245a48a : JumpDefect [(1, 38), (40, 41)]
    [(37, 38, 40)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1936/544#art:1: number in the line
theorem par_jump_2254d05aecf3 : JumpDefect [(1, 22), (24, 31)]
    [(21, 22, 24)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1937/509#art:1: number in the line
theorem par_jump_df2d8688352b : JumpDefect [(1, 54), (56, 109)]
    [(53, 54, 56)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1939/1898#art:129: broken line
theorem par_jump_5d43e0a7c0b4 : JumpDefect [(1, 3), (127, 127)]
    [(2, 3, 127)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1939/721#regolamento-per-le-case:di: number in the line (+ 1 more, also read wrongly)
theorem par_jump_15092693c13b : JumpDefect [(44, 44), (81, 81)]
    [(0, 44, 81)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1942/262#art:2000-2499/art:2425: number in the line
theorem par_jump_16461ce844fe : JumpDefect [(1, 17), (19, 21)]
    [(16, 17, 19)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1942/262#art:2000-2499/art:2426: number in the line
theorem par_jump_95fc2ec41d99 : JumpDefect [(1, 4), (6, 6), (9, 12)]
    [(3, 4, 6), (4, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- normativa/regio-decreto/1942/262#art:2000-2499/art:2427: number in the line
theorem par_jump_c76694672bcf : JumpDefect [(1, 8), (10, 12), (14, 22)]
    [(7, 8, 10), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 9), (9, 9), (9, 9), (9, 10)] [(9, 9)] = false := by decide +kernel
example : chkRepeat [(1, 9), (9, 9), (9, 9), (9, 10)] [] = false := by decide +kernel
example : chkJump [(1, 13), (15, 28)] [(12, 13, 16)] = false := by decide +kernel
example : chkDate 1893 6 30 30 = false := by decide  -- the last day of that month exists

end National.DefIT
