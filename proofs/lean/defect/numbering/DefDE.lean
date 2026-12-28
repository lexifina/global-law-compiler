-- proof-id: pf-08041523ffdd
import SeqFaults
import DateFaults
/-!
# Germany: numbered lists and dates that depart from the plain order

1 of the 42 theorems are the proof of a published error record. The other 41 were each compared with the held text of
the provision named above them. In 5 the numbers are printed as stated and the law itself explains the repeat or the
gap: a true statement about the printed numbering, not a fault. In 7 they are printed as stated and the held text
does not explain it: every one was read with its surrounding text, and none is claimed
here as an error. 29 are withdrawn: the list had been read wrongly from the text, so the statement says nothing
about the law. The withdrawn and the explained ones were first sorted by rule. Then each was read once, in the
provision named above it, from an extract of the held text at the places concerned, and the full text was opened
where the extract did not settle the matter: 102 of 9,081 over all ten countries changed class. Where a comment only
counts further provisions, those were sorted by rule. Where one theorem stands for several provisions, the comment
names one of the strongest class and counts the others.

A list is written by its runs of consecutive numbers: `[(1, 3), (3, 7)]` is 1, 2, 3, 3, 4, 5, 6, 7. `RepeatDefect`
and `JumpDefect` (lib/SeqFaults.lean) give every place, counted from 0, where a number repeats or numbers are left
out; `NoSuchDate y m d n` (lib/DateFaults.lean) says that month `m` has `n` days. Encoded: the numbers as printed, in
document order; a list may start after its first number when that stands in the heading line. The line above each
names the provision (act#place), except where the text explains nothing. -/
namespace National.DefDE
open SeqFaults DateFaults

/-! ## Carried by a published error record (1)

Each is the proof behind the error record named above it (`errors/`): two items of one list of the law bear the same
number, or a printed date does not exist. -/
-- error record 01e9744613a8dc9c056fca9918b5: bund/gesetze/lngg#par:13
theorem date_2025_6_31 : NoSuchDate 2025 6 31 30 := noSuchDate (by decide)

/-! ## Printed twice, and not explained by the text (2)

The number stands twice in one list or in two articles in a row, and nothing in the held text explains it. All were
read in place. No error is
claimed, and the provisions are not named. -/
theorem par_repeat_2e057c323e70 : RepeatDefect [(1, 8), (8, 8)]
    [(7, 8)] := repeatDefect _ _ (by decide +kernel)
theorem par_repeat_89ef7ecc3247 : RepeatDefect [(1, 42), (42, 42)]
    [(41, 42)] := repeatDefect _ _ (by decide +kernel)

/-! ## Numbers left out, and not explained by the text (5)

The numbers are printed as stated and the held text does not say why some are missing. All were read in place. Mostly
the held text is the law as in force, or a translation, where a repealed item can vanish without a mark; the held
copy may also have lost a line. No error is claimed,
and the provisions are not named. -/
theorem par_jump_85edfe27704c : JumpDefect [(1, 1), (3, 5)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_fa87ec31fee9 : JumpDefect [(1, 4), (6, 6)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_5133c0bc7fcd : JumpDefect [(1, 4), (6, 7)]
    [(3, 4, 6)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_bfe000c5cbbb : JumpDefect [(1, 5), (7, 7)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
theorem par_jump_4fbb504dc79d : JumpDefect [(1, 1), (4, 4)]
    [(0, 1, 4)] := jumpDefect _ _ (by decide +kernel)

/-! ## Printed as stated, and explained by the law (5)

True statements about the printed numbering, not faults. Repealed or reserved item: the text says so in place of the
item. Amending text: only the changed items are printed, or the new text is quoted beside the old. Suffix or variant:
5bis, 5a or 5/1 follows 5, or two alternatives share a number. Annex and second text: each has its own numbering.
Versions: the wordings for two regions, dates or languages follow each other. Budget headings: only the headings that
receive money are listed. -/
-- bund/gesetze/altzertg#par:1: repealed or reserved item
theorem par_jump_3d7585eafc8f : JumpDefect [(1, 6), (8, 11)]
    [(5, 6, 8)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/tvmindestlohn_maler_12#par:2: repealed or reserved item (+ 2 read wrongly)
theorem par_jump_594ce4a888d3 : JumpDefect [(1, 2), (4, 4)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/stvzo_2012#par:69a: repealed or reserved item
theorem par_jump_f31123d5e52b : JumpDefect [(1, 10), (14, 20)]
    [(9, 10, 14)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/gewo#par:145: repealed or reserved item
theorem par_jump_fc5dad7b173a : JumpDefect [(1, 2), (6, 9)]
    [(1, 2, 6)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/weinv_1995#par:53: repealed or reserved item
theorem par_jump_348422237d99 : JumpDefect [(1, 2), (4, 24)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)

/-! ## Withdrawn: the list was read wrongly (29)

The theorem is true of its own numbers, but the law does not print them as one list, so it says nothing about the
law. Two lists; outer and inner list: numbers of different lists were joined. New heading: another list begins there.
Two columns: a table or two languages side by side. Number in the line: the number said to be missing is printed
inside a line or in another form. Not an item number: part of a longer label, an amount, a reference. Items between:
items with those numbers stand between the two and were missed, or belong to another list. Another series; broken
line; printed range: the next number is not the next item. -/
-- bund/gesetze/beschg#par:11: two lists
theorem par_repeat_262e8db2315c : RepeatDefect [(1, 2), (2, 3)]
    [(1, 2)] := repeatDefect _ _ (by decide +kernel)
-- bund/gesetze/klfzkv-binsch#par:14: two lists
theorem par_repeat_1a409a12ec9e : RepeatDefect [(1, 3), (3, 7)]
    [(2, 3)] := repeatDefect _ _ (by decide +kernel)
-- bund/gesetze/umstg#par:1: two lists
theorem par_repeat_254dc8eac601 : RepeatDefect [(1, 5), (5, 5), (5, 5)]
    [(4, 5), (5, 5)] := repeatDefect _ _ (by decide +kernel)
-- bund/gesetze/hstruktg_2#art:1: number in the line
theorem par_jump_0eb45ed665af : JumpDefect [(2, 2), (5, 5)]
    [(0, 2, 5)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/_blg_5#par:1: number in the line
theorem par_jump_ef4fa7b9c972 : JumpDefect [(2, 3), (5, 5)]
    [(1, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/_blg_6#par:4: number in the line
theorem par_jump_9b623b26a99e : JumpDefect [(2, 4), (6, 6), (8, 11), (13, 13)]
    [(2, 4, 6), (3, 6, 8), (7, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/aslwapfg#par:1: number in the line
theorem par_jump_34371ea6235c : JumpDefect [(1, 3), (5, 7)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/azrg#par:6: number in the line
theorem par_jump_4b5a0515c7af : JumpDefect [(1, 9), (11, 11)]
    [(8, 9, 11)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/azrg-dv#par:8: number in the line
theorem par_jump_f06e2bf3a0aa : JumpDefect [(1, 32), (34, 39)]
    [(31, 32, 34)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/b_rsg_2007#par:17: number in the line (+ 1 more, also read wrongly)
theorem par_jump_3f4eafdcc92c : JumpDefect [(1, 3), (5, 6)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/binschstro_2012#par:6-16: number in the line (+ 1 more, also read wrongly)
theorem par_jump_e111e03417b5 : JumpDefect [(1, 3), (6, 6)]
    [(2, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/beg_ndg_3#art:iii: number in the line
theorem par_jump_96eb7212f427 : JumpDefect [(1, 3), (5, 12), (14, 17)]
    [(2, 3, 5), (10, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/bfag#par:8: number in the line
theorem par_jump_11d00b3f943b : JumpDefect [(1, 2), (5, 6), (9, 9)]
    [(1, 2, 5), (3, 6, 9)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/gleichberg#art:8i: number in the line
theorem par_jump_061aba38e597 : JumpDefect [(1, 2), (4, 11)]
    [(1, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/binschstro_2012#par:3-16: number in the line (+ 3 more, also read wrongly)
theorem par_jump_d40430729c70 : JumpDefect [(1, 1), (3, 3)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/binschstro_2012#par:6-28: number in the line
theorem par_jump_d4615dcd4215 : JumpDefect [(1, 1), (3, 18)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/binschstro_2012#par:6-28a: number in the line (+ 1 more, also read wrongly)
theorem par_jump_e231e0bcf29f : JumpDefect [(1, 3), (5, 5)]
    [(2, 3, 5)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/binschstro_2012#par:26-2: number in the line (+ 2 more, also read wrongly)
theorem par_jump_9fbde5af7d1a : JumpDefect [(1, 1), (3, 4)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/fpkv#par:1: number in the line
theorem par_jump_c4619e537496 : JumpDefect [(1, 12), (14, 17)]
    [(11, 12, 14)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/karbv#par:11: outer and inner list
theorem par_jump_11ca18252f0f : JumpDefect [(1, 2), (11, 13)]
    [(1, 2, 11)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/kfzversnatostatano#art:1: number in the line (+ 1 more, also read wrongly)
theorem par_jump_4cc0632a44cb : JumpDefect [(2, 2), (4, 5)]
    [(0, 2, 4)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/milchfettg#par:30: number in the line
theorem par_jump_2db5b2422aed : JumpDefect [(1, 5), (7, 9)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/milchfettg#par:32: number in the line
theorem par_jump_8eee8661b847 : JumpDefect [(1, 13), (15, 15)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/mitbestgwo_2_2002#par:30: number in the line
theorem par_jump_1e9ce53119ee : JumpDefect [(1, 5), (7, 15)]
    [(4, 5, 7)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/mitbestgwo_2_2002#par:59: number in the line (+ 1 more, also read wrongly)
theorem par_jump_be5a58ed13c9 : JumpDefect [(1, 11), (13, 18)]
    [(10, 11, 13)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/mitbestgwo_3_2002#par:59: number in the line
theorem par_jump_41d1246c9dbb : JumpDefect [(1, 13), (15, 18)]
    [(12, 13, 15)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/preisv_1_82#par:2: number in the line
theorem par_jump_71c2e845876d : JumpDefect [(1, 5), (8, 11)]
    [(4, 5, 8)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/sbkbg#par:2: number in the line
theorem par_jump_cb1f51af5a5f : JumpDefect [(1, 1), (3, 3), (6, 6)]
    [(0, 1, 3), (1, 3, 6)] := jumpDefect _ _ (by decide +kernel)
-- bund/gesetze/vreformg#art:24: number in the line
theorem par_jump_210e1239fb8c : JumpDefect [(1, 1), (3, 7)]
    [(0, 1, 3)] := jumpDefect _ _ (by decide +kernel)

/-! ## Controls: the same checkers refuse a planted fault -/
example : chkRepeat [(1, 2), (2, 3)] [(2, 2)] = false := by decide +kernel
example : chkRepeat [(1, 2), (2, 3)] [] = false := by decide +kernel
example : chkJump [(2, 2), (5, 5)] [(0, 2, 6)] = false := by decide +kernel
example : chkDate 2025 6 30 30 = false := by decide  -- the last day of that month exists

end National.DefDE
