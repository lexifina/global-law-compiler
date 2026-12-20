# Shared numeral regression set (scripts family)

`numerals.jsonl`: one line per case, `{"gid", "line", "key", "src"}` (and `"reader": "lead_designation"` for
the Bengali first-body-line cases). `key` is the hook's `step:label` (for example `art:182`, `chp:1`, `art:3_1`;
a suffix is joined with `_`), or `null` when the hook must abstain. `gid` null means no grammar: the hook abstains.

140 cases over all 28 grammars: 112 positives, 28 must-abstain negatives. Negatives include the repeated CJK units
(第十十条, 第十百条, 第百百条, 第二十十条, 第条), a Myanmar letter printed for zero, Lao number words glued to a
title, a Latin letter inside a Cyrillic word, Bengali headings whose title cites another section, ordinal words
that have no table yet (Bulgarian Част първа, Kyrgyz Статья пятая), and lines with no grammar
(1 § i lagen, 3. cikk szerint, 2 luku Yleiset säännökset): recognition without a grammar is not heading evidence.

Use: layout lanes, land-prov and PDF readers replay this set against their own label reader (map their step
words to these keys) instead of writing a second set. `compiler/tests/scripts/test_fixtures.py` replays it
against `hook.designation` / `hook.lead_designation`. The set tests designations on heading lines only; the
label grammar is not a general heading detector, and a body cross-reference at the start of a line reads.
