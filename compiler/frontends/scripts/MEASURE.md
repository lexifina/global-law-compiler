# Scripts family: measurements of the layout lanes' non-Latin trees

Read only, at most 200 trees per unit, unit and script from `docs/families/scripts-coverage.tsv`.
These are read rates and agreement, **not exactness**: no gold yet.

    cd compiler/frontends
    python -m scripts.measure            <gen dir> ../../docs/families/scripts-coverage.tsv out.json
    python -m scripts.measure --potential <gen dir> ../../docs/families/scripts-coverage.tsv out.json

- `main`: for every provision or division node, does the lane carry a printed label
  (`label_source == "text"`), and does `hook.designation` read one from the first line of the node's own segment.
- `potential`: provisions per tree in the lane against the provision designations that the hook reads on the lines of the
  same source blob (front matter skipped).

## glc-f-land-act gen1 (measured 21:18Z 15 Dec: 69 complete shards; non-Latin trees only in s603)

| script | trees | units | lane provisions | lane label "text" | hook provisions | trees with more than 1 (hook) |
|---|---|---|---|---|---|---|
| Jpan | 115 | 110 | 115 | 0 | 1,131 | 109 |
| Cyrl | 120 | 106 | 120 | 0 | 3,925 | 55 |
| Hans | 14 | 14 | 14 | 0 | 357 | 10 |
| Geor | 7 | 7 | 7 | 0 | 162 | 7 |
| Arab | 8 | 8 | 8 | 0 | 2 | 1 |
| Armn, Beng, Deva, Ethi, Grek, Gujr, Mymr, Thaa, Thai | 38 | 34 | 38 | 0 | 0 | 0 |

Finding: land-act's non-Latin trees are flat (one provision with label_source "counted" per tree). The hook reads
article designations in the same blobs (spot checks: 第12条→12, 第十条→10, Чл. 110→110, მუხლი 135→135, المادة 1→1).
Request to land-act (the emitter), through status and PROGRESS: call `hook.grammar_for` then `hook.designation` (pin
below) on the non-Latin units and rebuild those shards.

## glc-f-repo-act dev/s00 (200 trees; non-Latin units n:gr, n:lb, n:cn)

| script | trees | lane provisions | lane label "text" | hook provisions | both read, same number |
|---|---|---|---|---|---|
| Grek (n:gr) | 15 | 236 | 229 | 242 | 229 of 229 |
| Arab (n:lb) | 18 | 40 | 33 | 38 | 33 of 33 |
| Hans (n:cn) | 12 | 12 | 0 | 133 | — (flat) |

The Greek line `Άρθρο 22 Μη διακριτική μεταχείριση` was read by the hook as 22μη (a letter suffix taken across a
space). It is fixed here: a Greek letter after a space counts as a suffix only at the end of the line. Before the fix,
225 of 229 agreed; after it, 229 of 229. The regression cases are in test_labels.py. n:cn in repo-act is flat as
well (12 trees, one provision each; the hook reads 133 article lines, for example 第一条, 第二条).

Agreement between two parsers is not gold: both can be wrong in the same way.

## Eight new grammars against file-name numbers (15 Dec, samples of 300 files per script)

Only files where `grammar_for` selects the grammar are counted; the reference is the number in the file name; the
input is the heading lines (`#`), else the first three non-empty lines. Agreement with file names is not gold.

| grammar | selected | agree | None | disagree | not selected (English share) |
|---|---|---|---|---|---|
| my-Mymr/1 | 191 | 191 | 0 | 0 | 97 |
| lo-Laoo/1 | 125 | 115 | 10 | 0 | 153 |
| km-Khmr/1 | 64 | 64 | 0 | 0 | 219 |
| ne-Deva/1 | 164 | 164 | 0 | 0 | 110 |
| bn-Beng/1 | 141 | 141 | 0 | 0 | 128 |
| mn-Cyrl/1 | 286 | 279 | 7 | 0 | — |
| am-Ethi/1 | 2 | 2 | 0 | 0 | 259 |

Lao Nones: number words glued to the title (e.g. ມາດຕາສາມສິບຫົກການ…) and one file that starts with a chapter.
Mongolian Nones: a chapter heading plus two or three title lines come before the article line (the measurement
reads three lines only). Bengali: all 141 read through `lead_designation` (number plus danda on the first body
line); before the title-abstention rule, 2 disagreed (headings citing another section). The Ethiopia corpus is
mostly English, so am is tiny. hi-Deva has no Hindi sample in this run (ne shares the script).

## Index-side label rates, siblings and the four warning signs (15 Dec, 51 national units, 4,459,631 provisions)

    cd compiler/frontends
    python -m scripts.signs index <idx dir> <nat.tsv> signs_index.json     # read only, one process per unit
    python -m scripts.signs table signs_index.json

Index copy: the national index `provisions.parquet` of each non-Latin unit (columns act_id, path, label_raw,
text, context). Per provision: **baseline** = the index carries a raw label; **hook read** = `hook.designation`
reads a designation from the first line of label_raw (or of the text when label_raw is empty); **agree** =
the hook's number equals the number of the index path's last step (separators `-` `.` `_` unified, leading
zeros dropped per segment, supplementary blocks keyed `date-number` compared on the number). Siblings:
provisions with the same (act, context, path[:-1]); a label held by k >= 2 siblings counts k times; equal
numbers under different parents never join (FLAG-10175, tested). Signs per unit: (a) share of acts with no
provision read, (b) share of numbered index provisions whose number the hook reproduces, (c) share of
hook-labelled siblings sharing a label, (d) share of text inside read provisions; thresholds 0.20, 0.80,
0.20, 0.50 as in the Decisions tab.

| script | units | provisions | baseline label % | hook read % | hook agrees with index % of read | siblings shared: index path % | raw label % | hook % |
|---|---|---|---|---|---|---|---|---|
| Arab | 21 | 1547590 | 63.5 | 59.0 | 98.1 | 1.4 | 2.0 | 2.7 |
| Cyrl | 11 | 1232197 | 70.3 | 61.1 | 96.3 | 1.0 | 1.8 | 2.4 |
| Jpan | 1 | 435270 | 6.1 | 9.3 | 82.3 | 0.0 | 45.1 | 3.1 |
| Kore | 2 | 318868 | 5.3 | 90.4 | 100.0 | 0.0 | 0.0 | 0.1 |
| Grek | 2 | 197256 | 84.0 | 85.7 | 99.4 | 39.9 | 43.6 | 42.4 |
| Hant | 2 | 178403 | 12.8 | 0.1 | 2.2 | 0.8 | 6.2 | 12.3 |
| Hans | 1 | 175965 | 91.4 | 90.9 | 99.7 | 0.0 | 0.1 | 0.1 |
| none | 1 | 74341 | 88.0 | 0.0 | - | 2.6 | 2.9 | - |
| Mymr | 1 | 56108 | 16.2 | 1.9 | 0.0 | 78.6 | 7.2 | 88.8 |
| Thai | 1 | 52578 | 6.6 | 86.5 | 92.4 | 0.0 | 5.5 | 0.7 |
| Hebr | 1 | 35156 | 95.2 | 96.8 | 96.7 | 19.1 | 21.9 | 22.9 |
| Laoo | 1 | 30825 | 1.1 | 42.8 | 93.6 | 0.1 | 12.7 | 1.1 |
| Beng | 1 | 30437 | 6.7 | 0.0 | - | 1.1 | 45.1 | - |
| Armn | 1 | 25765 | 90.4 | 91.1 | 94.4 | 0.0 | 3.7 | 3.9 |
| Geor | 1 | 24059 | 97.4 | 96.8 | 75.3 | 0.1 | 18.9 | 19.0 |
| Deva | 1 | 21849 | 35.9 | 1.7 | 0.0 | 0.0 | 0.0 | 15.2 |
| Khmr | 1 | 21223 | 7.4 | 23.6 | 100.0 | 0.2 | 2.0 | 0.0 |
| Thaa | 1 | 1741 | 73.3 | 9.5 | 0.6 | 0.0 | 45.0 | 0.0 |
| ALL | 51 | 4459631 | 54.1 | 55.4 | 97.2 | 3.9 | 5.7 | 5.3 |

| cc | grammar | provisions | (a) acts with no provision read | (b) index numbers found | (c) siblings sharing a hook label | (d) text in read provisions | tripped |
|---|---|---|---|---|---|---|---|
| ae | ar-Arab/1 | 13604 | 0.692 | 0.755 | 0.024 | 0.392 | abd |
| af | fa-Arab/1 | 13721 | 0.980 | 0.027 | 0.046 | 0.024 | abd |
| am | hy-Armn/1 | 25765 | 0.000 | 0.860 | 0.039 | 0.896 | - |
| bd | bn-Beng/1 | 30437 | 1.000 | 0.000 | - | 0.000 | abd |
| bg | bg-Cyrl/1 | 313372 | 0.152 | 0.894 | 0.006 | 0.624 | - |
| bh | ar-Arab/1 | 67167 | 0.183 | 0.957 | 0.095 | 0.650 | - |
| by | ru-Cyrl/1 | 50234 | 0.901 | 0.978 | 0.027 | 0.220 | ad |
| cn | zh-Hans/1 | 175965 | 0.694 | 0.957 | 0.001 | 0.314 | ad |
| cy | el-Grek/1 | 12273 | 1.000 | 0.000 | - | 0.000 | abd |
| dz | ar-Arab/1 | 167102 | 1.000 | 0.002 | 0.000 | 0.001 | abd |
| eg | ar-Arab/1 | 159012 | 0.493 | 0.955 | 0.064 | 0.420 | ad |
| ge | ka-Geor/1 | 24059 | 0.000 | 0.744 | 0.190 | 0.985 | b |
| gr | el-Grek/1 | 184983 | 0.468 | 0.967 | 0.424 | 0.753 | ac |
| hk | none | 74341 | 1.000 | 0.000 | - | 0.000 | abd |
| il | he-Hebr/1 | 35156 | 0.002 | 0.936 | 0.229 | 0.955 | c |
| iq | ar-Arab/1 | 22927 | 0.425 | 0.968 | 0.030 | 0.471 | ad |
| ir | fa-Arab/1 | 104115 | 0.733 | 0.989 | 0.012 | 0.587 | a |
| jo | ar-Arab/1 | 60703 | 0.011 | 0.993 | 0.010 | 0.990 | - |
| jp | ja-Jpan/1 | 435270 | 0.575 | 0.078 | 0.031 | 0.117 | abd |
| kg | ky-Cyrl/1 | 26000 | 0.003 | 0.920 | 0.004 | 0.968 | - |
| kh | km-Khmr/1 | 21223 | 0.749 | 0.244 | 0.000 | 0.298 | abd |
| kp | ko-Kore/1 | 17033 | 0.003 | 0.998 | 0.000 | 0.970 | - |
| kr | ko-Kore/1 | 301835 | 0.004 | 0.900 | 0.001 | 0.924 | - |
| kw | ar-Arab/1 | 6035 | 0.908 | 0.952 | 0.069 | 0.289 | ad |
| kz | ru-Cyrl/1 | 76153 | 0.152 | 0.930 | 0.110 | 0.848 | - |
| la | lo-Laoo/1 | 30825 | 0.654 | 0.411 | 0.011 | 0.339 | abd |
| lb | ar-Arab/1 | 437637 | 0.357 | 0.996 | 0.011 | 0.567 | a |
| ly | ar-Arab/1 | 31835 | 0.034 | 0.953 | 0.040 | 0.872 | - |
| ma | ar-Arab/1 | 21170 | 0.542 | 0.571 | 0.021 | 0.515 | ab |
| me | sr-Cyrl/1 | 292103 | 0.928 | 0.073 | 0.000 | 0.027 | abd |
| mk | mk-Cyrl/1 | 149821 | 0.117 | 0.966 | 0.005 | 0.926 | - |
| mm | my-Mymr/1 | 56108 | 0.787 | 0.000 | 0.888 | 0.014 | abcd |
| mn | mn-Cyrl/1 | 17284 | 0.006 | 0.857 | 0.001 | 0.973 | - |
| mo | zh-Hant/1 | 28203 | 0.999 | 0.000 | 0.000 | 0.000 | abd |
| mr | ar-Arab/1 | 32896 | 0.993 | 0.038 | 0.000 | 0.035 | abd |
| mv | dv-Thaa/1 | 1741 | 0.177 | 0.001 | 0.000 | 0.824 | b |
| np | ne-Deva/1 | 21849 | 0.704 | 0.000 | 0.152 | 0.007 | abd |
| om | ar-Arab/1 | 16432 | 0.890 | 0.016 | 0.087 | 0.052 | abd |
| ps | ar-Arab/1 | 29038 | 0.123 | 0.859 | 0.028 | 0.217 | d |
| qa | ar-Arab/1 | 67406 | 0.415 | 0.666 | 0.053 | 0.314 | abd |
| rs | sr-Cyrl/1 | 163386 | 0.487 | 0.470 | 0.021 | 0.230 | abd |
| ru | ru-Cyrl/1 | 60143 | 0.735 | 0.982 | 0.074 | 0.461 | ad |
| sa | ar-Arab/1 | 7197 | 0.987 | 0.004 | 0.000 | 0.011 | abd |
| sd | ar-Arab/1 | 14328 | 0.009 | 0.846 | 0.008 | 0.830 | - |
| sy | ar-Arab/1 | 24391 | 0.816 | 0.918 | 0.025 | 0.566 | a |
| th | th-Thai/1 | 52578 | 0.010 | 0.799 | 0.007 | 0.791 | b |
| tj | tg-Cyrl/1 | 55053 | 0.905 | 0.924 | 0.029 | 0.280 | ad |
| tn | ar-Arab/1 | 226127 | 0.634 | 0.403 | 0.000 | 0.177 | abd |
| tw | zh-Hant/1 | 150200 | 0.987 | 0.000 | 0.126 | 0.001 | abd |
| ua | uk-Cyrl/1 | 28648 | 0.840 | 0.958 | 0.063 | 0.523 | a |
| ye | ar-Arab/1 | 24747 | 0.006 | 0.967 | 0.012 | 0.929 | - |

Signs tripped over 51 units: a 33, b 24, c 3, d 28

Reading of these numbers (diagnostic; not exactness, no gold):
- Against the report's non-Latin baselines (Arabic 43.7, CJK 1.9, Armenian 0, Thaana 0, siblings 15.4 %), the
  hook reads a designation on 55.4 % of all 4.46 M index provisions and the read number agrees with the index
  path on 97.2 % of reads; Hans 90.9 % read / 99.7 % agree, Kore 90.4 / 100, Armn 91.1 / 94.4, Thaa 9.5 / 0.6.
- Hook sibling sharing is 5.3 % pooled against 15.4 % in the report. Grek (42.4 %) and Mymr (88.8 %) share
  as much under the index path itself (39.9 %, 78.6 %): their index groups paragraphs under one parent with
  repeated numbers, an index-layout property, not a hook error.
- Low read rates where the index cannot show the label: tw and mo (Hant) index rows carry the article only in the path
  (label_raw empty, text is the body), so the hook has nothing to read on the index side. mm and np index text is
  English (Latin), so the Burmese and Devanagari grammars do not apply there. bd keeps the number in the first body
  line (`lead_designation`, not measured here). hk has no single grammar (mixed zh/en, grammar None by design).
- Disagreements inspected (spot samples): ge label_raw holds the chapter heading on article rows ('თავი III' on art:7),
  jp suppl rows carry their own article number ('第一条' under suppl:s22-61) and ranges ('第百五十五条から第百五十七条まで'),
  mv chap keys are running ordinals (chap:106 for 'ހަތަރުވަނަ ބާބު', chapter 4). In each the hook reads the printed label.
- Signs (a) and (d) trip on most units for the same index-side reason (label only in the path); they are meant for
  trees and are re-measured on emitted shards with `python -m scripts.signs trees` (next section).

## Trees: the layout lanes' own labels against the hook (15 Dec, 22:50Z)
Command, per shard: `python -m scripts.signs trees <shard dir> ../../docs/families/scripts-coverage.tsv <index dir> out.json`.
"Lane" scores the labels the layout lane printed in its trees; "hook" scores this family's hook reading the first line
of each provision segment. Signs as in the index section (a: share of files with no label read; b: agreement with the
index label; c: sibling sharing; d: share of provisions labelled). Thresholds a 0.20, b 0.80, c 0.20, d 0.50.
Shards read (copies of the stores, read only): glc-f-repo-act dev s00 (run dev-dd646d9; units n:cn, n:gr, n:lb),
glc-f-land-act dev s00 (run landact-dev; unit 2:th-royal-gazette-secondary), glc-f-repo-prov gen1 s1014
(run repo_prov-gen1, commit 30cdb6b; unit n:af).

| Unit | Provisions | Lane b | Hook b | Lane c | Lane d | Hook d | Lane a | Hook a |
|---|---|---|---|---|---|---|---|---|
| n:gr | 236 | 0.996 | 0.996 | 0.026 | 0.98 | 0.95 | 0 | 0.47 |
| n:lb | 40 | 1.0 | 1.0 | 0 | 0.71 | 0.42 | 0 | 0.33 |
| n:af | 11,688 | 1.0 | 0.032 | 0 | 0.996 | 0.028 | 0.0015 | 0.97 |
| n:cn | 12 | - | - | - | - | - | - | - |
| 2:th-royal-gazette-secondary | 2 | - | - | - | - | - | - | - |

Reading:
- n:gr and n:lb: the lane and the hook agree with the index on every label both read (b at least 0.996); the hook reads
  229 of 236 Greek segments and shares siblings at the same low rate as the lane (0.026).
- n:af: repo-prov's Afghan provisions are file-level (11,685 files, one provision each), so a segment's first line is
  body text, not a heading; the lane takes its numbers from the file names (file-name agreement 956 of 973, measured
  earlier). The hook's high a and low d here are the expected result of one provision per file, not a lane fault.
- n:cn and th: the provisions carry no labels in either the lane or the index; no sign is computed.
- No sign trips for any lane on these shards.

## Mongolian paragraph rule: prefix check (15 Dec, 23:00Z)
New rule: mn-Cyrl/1 reads "N.M." as par:M and "N.M.K." as item:K (raw keeps the prefix). Check: for every row of the mn
index whose last path step is art:N, each body line (after the first) that the rule reads, compared on its first
printed number with N. Result: 86,175 lines read, 83,098 agree (96.4%), 3,077 differ; the samples of the difference are
rows whose text runs into the next article (index segmentation), not misreadings. Dates ("2002.01.10"), bare "10.1"
without the closing dot and four-level numbers abstain (tests in test_mn_par.py).

## Armenian and Thaana, separately from the pooled results (15 Dec, about 22:55Z; diagnostic, not gold)

Armenian (hy-Armn/1), corpus armenia-law (index am, commit f8fe1fad), 25,588 article files. Sample of 600 files
(sorted list, seed 1215). Input: the first line of each file. Reference: the number in the file name (`~n` is dropped).
Old and new code are run on the same 600 lines.

| code | article read, agrees | article read, disagrees | division read (chapter, part) | nothing read |
|---|---|---|---|---|
| 96903bd | 507 | 0 | 16 | 77 |
| this commit | 517 | 0 | 80 | 3 |

What changed: superscript article numbers (`Հոդված 7¹` gives art:7_1, the inserted-article mark, as in the Georgian and
Cyrillic rules), dotted annex numbers (`Հավելված 17.83` gives ann:17.83), and capitals spaced out letter by letter
(`Գ Լ ՈՒ Խ 4` gives chp:4; `Բ Ա Ժ Ի Ն 8` gives pt:8). The 3 lines still unread are `ՀԻՆԳԵՐՈՐԴ ԵՆԹԱԲԱԺԻՆ` (an ordinal word),
`Կ Ա Ն Ո Ն Ա Գ Ի Ր Ք` (a title with no number) and a note about amendments. Index side (signs.py): 1,252 article
rows "disagree" only because the index flattens 7¹ to art:7.1 while its label_raw says `Հոդված 7`. The printed
label is the one with the superscript.

Thaana (dv-Thaa/1), index mv, 1,277 article rows. The pooled 9.5 % read rate comes from the index label_raw
(`Art. 123`, Latin script, which the Thaana grammar does not read). On the first line of the text: 869 of 1,277 read
(68.1 %), 866 agree. The 868 rows without an `x` suffix: 866 read (99.8 %). The 409 rows with an `x` suffix
(art:6x-1) begin with an unnumbered heading, so the grammar reads nothing there, which is correct. The 3 that
disagree are `(ށ)` item lines (item:ށ) on x-rows, not articles.
