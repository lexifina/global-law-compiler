# Language part of the identifier for the scripts family (P9)

Each grammar id is `<BCP 47 language>-<script subtag>/<version>`; the language and script part is the
language tag that P9 puts in the identifier for text read under that grammar. The hook picks the grammar
from the unit's census languages (`hook.LANG`) and a per-file letter share of at least 0.6 in the
grammar's script; otherwise it abstains (None) and the layout lane keeps its own rules.

| census language | grammar | BCP 47 tag | script |
|---|---|---|---|
| ru | ru-Cyrl/1 | ru-Cyrl | Cyrillic |
| uk | uk-Cyrl/1 | uk-Cyrl | Cyrillic |
| bg | bg-Cyrl/1 | bg-Cyrl | Cyrillic |
| mk | mk-Cyrl/1 | mk-Cyrl | Cyrillic |
| sr | sr-Cyrl/1 | sr-Cyrl | Cyrillic |
| kk | kk-Cyrl/1 | kk-Cyrl | Cyrillic |
| ky | ky-Cyrl/1 | ky-Cyrl | Cyrillic |
| tg | tg-Cyrl/1 | tg-Cyrl | Cyrillic |
| ka | ka-Geor/1 | ka-Geor | Georgian |
| hy | hy-Armn/1 | hy-Armn | Armenian |
| he | he-Hebr/1 | he-Hebr | Hebrew |
| ar | ar-Arab/1 | ar-Arab | Arabic |
| fa | fa-Arab/1 | fa-Arab | Arabic |
| dv | dv-Thaa/1 | dv-Thaa | Thaana |
| th | th-Thai/1 | th-Thai | Thai |
| ja | ja-Jpan/1 | ja-Jpan | Japanese (Han + kana) |
| ko | ko-Kore/1 | ko-Kore | Korean (Hangul + Hanja) |
| el | el-Grek/1 | el-Grek | Greek |
| zh (other units) | zh-Hans/1 | zh-Hans | Simplified Han |
| zh (units tw, hk, mo: `hook.HANT_UNITS`) | zh-Hant/1 | zh-Hant | Traditional Han |
| my | my-Mymr/1 | my-Mymr | Myanmar |
| lo | lo-Laoo/1 | lo-Laoo | Lao |
| km | km-Khmr/1 | km-Khmr | Khmer |
| ne | ne-Deva/1 | ne-Deva | Devanagari (Nepali) |
| hi | hi-Deva/1 | hi-Deva | Devanagari (Hindi) |
| bn | bn-Beng/1 | bn-Beng | Bengali (number may sit on the first body line: `hook.lead_designation`) |
| mn | mn-Cyrl/1 | mn-Cyrl | Cyrillic (Mongolian) |
| am | am-Ethi/1 | am-Ethi | Ethiopic (Amharic) |
| be | not mapped | (be-Cyrl when a grammar exists) | Cyrillic: the article words differ from Russian, so the hook abstains |

Notes on the eight grammars added on 15 Dec: Lao status tails such as (ໃໝ່) or (ປັບປຸງ) are dropped from the
label; a Khmer pair "ថ្មី … ចាស់" keeps the new number; a Myanmar letter ဝ printed for the digit zero makes the
hook abstain; a Bengali ধারা heading followed by title words abstains (titles often cite another section, e.g.
"ধারা ৬৭ লঙ্ঘনের দণ্ড" in section 49), while a bare number or one closed by a danda, colon, dot or dash reads.
The caller must pass heading lines only: a body cross-reference at the start of a line reads as a label. The label
grammar is not a general heading detector.

A unit with two or more mapped languages gets no unit-level grammar: the choice is per file (P9 language
test), and the hook abstains on mixed samples.

## Read rates
Not exact: no gold yet. Index-label baselines from the plan's census,
before script rules: Greek 81.6 %, Hangul 81.7 %, Arabic 43.7 %, CJK 1.9 %, Armenian 0 %, Thaana 0 %.
Measured agreement with a layout lane's own label digits (repo-act dev/s00, where both read a label):
Greek 229/229, Arabic 33/33 (`MEASURE.md`). Exactness waits on the gold.
