# Cross-test: scripts numerals vs the Japanese pilot's article keys

Compared: `scripts.labels.canon("ja-Jpan/1", s)` at glc-f-scripts 04a655c against
`jp_git.labels.art_key(s)` at glc-p5-jp 9d10a45, on the same 20 printed article labels
(run 15 Dec 21:58Z, one process). Agreement 13 of 20.

| printed | scripts 04a655c | P5 9d10a45 | correct |
|---|---|---|---|
| 第一万百五十六条 | 10156 | None | 10156 (万 not in the P5 unit set) |
| 第一万零一百五十六条 | 10156 | None | 10156 |
| 第十十条 | None | 20 | None (repeated unit) |
| 第十百条 | None | 110 | None (rising unit) |
| 第百百条 | None | 200 | None |
| 第千千条 | None | 2000 | None |
| 第二十十条 | None | 30 | None |

Agreed (13): 第一条 1; 第三条の二 3_2; 第一条ノ三 1_3; 第１８２条 182; 第１８２条の６ 182_6;
第八百十七条の十 817_10; 第一〇二条 102; 第百二条 102; 第一〇一五六条 10156;
第三十八条から第八十四条まで 38..84; 第条 None; 第〇条 0; 第零条 0.

Invalid-order rule here (numerals.cjk_int): inside a section the units 十 < 百 < 千 must strictly
descend, and the big units 億 > 万 must strictly descend across sections; a repeated or rising
unit, a zero filler not between a unit and a digit, or two digits in a row gives None.

Open for P5 and scripts to agree on: 第〇条 and 第零条 read as 0 in both; no article 0 is known
in the Japanese corpus, so an abstention may be the better reading (frequency not measured).
