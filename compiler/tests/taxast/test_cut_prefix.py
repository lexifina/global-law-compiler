"""Upstream payload cuts (FLAG-6 extended): the cut lengths measured in snapshot 20261215 are
2,000, 8,000 and 20,000 characters (264, 40 and 955 nodes at exactly that length, against 18,
0 and 0 one character shorter). A text cut there is read back as a cut prefix: its words up to
the last whole token are re-read under the exact transforms; it is never counted as exact and
the node keeps capped_payload."""
import pytest

from compiler.frontends.taxast import importer, spans
from compiler.tests.taxast.test_flags import doc_of, nd, rt


def words(n):
    return " ".join("w%d" % i for i in range(n))


@pytest.mark.parametrize("cap", sorted(importer.CAPS))
def test_cut_prefix(cap):
    full = words(cap // 3)
    assert len(full) > cap + 100
    text = full[:cap]
    src = full.encode()
    r = rt(doc_of([nd("A", text, dict(start=0, end=len(src)))], src), src)
    names = [w for i, w in r["faults"] if i == "A"]
    assert "capped_payload" in names and "span_cut_prefix" in names
    assert not r["tree"]["counters"]["eligible"]


def test_cut_prefix_not_exact():
    assert "cut_prefix" not in spans.EXACT and "cut_prefix" not in spans.APPROX


def test_cut_prefix_wrong_word():
    full = words(2000)
    text = full[:2000].replace("w100 ", "w999 ", 1)
    src = full.encode()
    r = rt(doc_of([nd("A", text, dict(start=0, end=len(src)))], src), src)
    names = [w for i, w in r["faults"] if i == "A"]
    assert "span_cut_prefix" not in names and "capped_payload" in names


def test_no_cut_prefix_off_cap():
    full = words(2000)
    text = full[:1999]
    src = full.encode()
    r = rt(doc_of([nd("A", text, dict(start=0, end=len(src)))], src), src)
    names = [w for i, w in r["faults"] if i == "A"]
    assert "span_cut_prefix" not in names and "capped_payload" not in names
