# Cross-test: scripts CJK designations vs land-prov line_label

Compared: `scripts.hook.designation("zh-Hans/1", line)` at glc-f-scripts (this commit) against
`landprov.labels.line_label(line)` at glc-f-land-prov c0d3f37 (labels.py identical at ca75172 and
at glc-f-land-prov-2 8d15632, same md5 9c2ff666), on the same 24 printed lines (run 15 Dec 21:12Z,
`python -m scripts.crosstest_landprov <ref>`). Keys mapped to land-prov's form (art:N, art:N-M,
chap, div, part). Agreement 16 of 24; scripts right on 24, land-prov right on 16.

| printed | scripts | land-prov | correct | cause in land-prov kan() |
|---|---|---|---|---|
| 第１８２条 | art:182 | None | art:182 | full-width digits are not in the pattern's class (translated only inside kan) |
| 第一〇二条 | art:102 | art:2 | art:102 | positional form summed, not concatenated |
| 第一万零五条 | art:10005 | None | art:10005 | 万 not a unit |
| 第一万二千条 | art:12000 | None | art:12000 | 万 not a unit |
| 第十十条 | None | art:20 | None | repeated unit accepted |
| 第十百条 | None | art:110 | None | rising unit accepted |
| 第百百条 | None | art:200 | None | repeated unit accepted |
| 第二十十条 | None | art:30 | None | repeated unit accepted |

Agreed (16): 第一条, 第十条, 第二十三条, 第一百零二条, 第一百一十条, 第三条之一 (3-1),
第十八条之二十 (18-20), 第182条, 第一千零一条, 第两百条, 第一章, 第三节, 第二编, 第五條,
第十二章 (ideographic space), 第条 (None).

Suggested for the land-prov owner (their code, their decision): call `scripts.numerals.cjk_int`
(or `scripts.hook.designation`) at the pinned scripts revision instead of `kan()`, or add 万/萬,
the positional form, full-width digits in the pattern, and the strict-descent rule. Frequency of
the eight forms in the F2A Chinese corpus is not measured here; 万 is needed for article numbers
of 10,000 and above only, the malformed forms are typing errors, the positional and full-width
forms do occur in printed Chinese and Japanese local regulations.
