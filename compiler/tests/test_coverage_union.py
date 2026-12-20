"""Coverage counts each text byte once: a second tree over the same text never lifts it above 100 %."""
import copy
from fixtures.synth import build
from glcv import checks


def test_second_tree_same_text_not_double_counted():
    b = build()
    ix = checks.Index(b)
    num, den = checks.coverage(ix)["structured"]
    assert num <= den
    extra = [dict(copy.deepcopy(n), node_key=n["node_key"] + "-dup") for n in b.rows("node")]
    b.tables["node"] = b.rows("node") + extra
    num2, den2 = checks.coverage(checks.Index(b))["structured"]
    assert den2 == den and num2 == num


def test_union_counts_overlap_once():
    assert checks._nonblank_union(b"abcdef", [(0, 4), (2, 6)]) == 6
    assert checks._nonblank_union(b"ab cd", [(0, 5), (1, 2)]) == 4
