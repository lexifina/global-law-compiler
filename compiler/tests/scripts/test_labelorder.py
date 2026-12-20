"""Label-order table docs/families/scripts-label-order.tsv: parses, counts are positive, steps are
step words or the two buckets, and the bucket share stays small."""
import collections
import os

from scripts import labelorder as L
from scripts import labels

TSV = os.path.join(os.path.dirname(__file__), "..", "..", "..", "docs", "families", "scripts-label-order.tsv")


def rows():
    with open(TSV, encoding="utf-8") as f:
        head = f.readline().rstrip("\n").split("\t")
        assert head == ["cc", "script", "grammar", "parent", "child", "count"]
        for l in f:
            cc, scr, gid, pa, ch, n = l.rstrip("\n").split("\t")
            yield cc, scr, gid, pa, ch, int(n)


def test_pair_and_step_word():
    assert L.pair(["chap:1", "art:3"], None) == ("chap", "art")
    assert L.pair(["art:3"], ["a1", "Heading"]) == (L.TOP, "art")
    assert L.pair([], None) is None
    assert L.step_word("号-公开发行证券的公司") == L.OTHER
    assert L.step_word("naredba-art:4") == "naredba-art"


def test_table_parses_and_steps_known():
    grammar_steps = {s for g in labels.GRAMMARS.values() for _, s, _, _ in g}
    tot = other = 0
    main = collections.Counter()
    for cc, scr, gid, pa, ch, n in rows():
        assert n > 0
        for s in (pa, ch):
            assert s in (L.TOP, L.OTHER) or L._STEP.match(s)
        tot += n
        other += n if L.OTHER in (pa, ch) else 0
        if ch in grammar_steps:
            main[cc] += n
    assert tot > 4_000_000
    assert other / tot < 0.01
    # each unit with a grammar has provisions on a step its grammars know
    ccs = {r[0] for r in rows() if r[2] != "none"}
    assert sum(1 for cc in ccs if main[cc] > 0) >= len(ccs) - 3
