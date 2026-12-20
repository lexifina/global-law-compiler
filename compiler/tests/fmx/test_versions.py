"""Version comparison: synthetic consecutive versions of one act."""
import unittest
from compiler.frontends.fmx.versions import compare, rates, series, tree_view


def rec(addr, text, leaf=True, span=(0, 10), marks=(), own=None, kind="paragraph"):
    marks = list(marks)
    return dict(addr=addr, kind=kind, root=False, leaf=leaf, text=text, blank=False, span=span, marks=marks,
                own=marks if own is None else own)


class T(unittest.TestCase):
    def test_unchanged_pairs_and_recall(self):
        old = [rec("a/1", "t1"), rec("a/2", "t2"), rec("a/3", "t3")]
        new = [rec("a/1", "t1"), rec("a/2", "t2"), rec("a/4", "t3")]
        c = compare(old, new)
        self.assertEqual((c["nodes"], c["nodes_same"]), (3, 2))
        self.assertEqual((c["text_matched"], c["text_matched_addr_same"]), (3, 2))

    def test_new_mark_containing_leaf_explains(self):
        m = (("32020R0001", "Art 2", "replaced"), (0, 20))
        old = [rec("a/2", "old")]
        new = [rec("a/2", "new", span=(5, 15), marks=[m])]
        c = compare(old, new)
        self.assertEqual((c["changed"], c["explained"], c["explained_on_leaf"]), (1, 1, 1))

    def test_ancestor_mark_must_contain_leaf(self):
        m = (("32020R0001", "Art 2", "replaced"), (0, 8))
        new = [rec("a/2", "new", span=(5, 15), marks=[m], own=[])]
        c = compare([rec("a/2", "old")], new)
        self.assertEqual((c["explained"], c["overlap_only"]), (0, 1))

    def test_mark_already_in_old_version_does_not_explain(self):
        m = (("32019R0009", "Art 1", "added"), (0, 20))
        old = [rec("a/1", "x", marks=[m])]
        new = [rec("a/1", "x2", marks=[m])]
        c = compare(old, new)
        self.assertEqual((c["explained"], c["covered_old_mark_only"]), (0, 1))

    def test_no_mark(self):
        c = compare([rec("a/1", "x")], [rec("a/1", "y")])
        self.assertEqual(c["no_mark"], 1)
        self.assertEqual(rates(c)["explained"], 0.0)

    def test_series_orders_and_drops_bad_days(self):
        s = series([("2021-03-01", "B"), ("2020-01-01", "A"), ("2021-02-30", "X")])
        self.assertEqual([(a[1], b[1]) for a, b in s], [("A", "B")])

    def test_new_mark_inside_leaf_explains(self):
        m = (("32020R0001", "Art 2", "replaced"), (7, 9))
        c = compare([rec("a/2", "old")], [rec("a/2", "new", span=(5, 15), marks=[m])])
        self.assertEqual((c["explained"], c["explained_mark_inside.structural"]), (1, 1))

    def test_old_mark_inside_leaf_does_not_explain(self):
        m = (("32019R0009", "Art 1", "added"), (7, 9))
        c = compare([rec("a/1", "x", marks=[m])], [rec("a/1", "x2", span=(5, 15), marks=[m])])
        self.assertEqual((c["explained"], c["overlap_only"]), (0, 1))

    def test_prev_alignment_keeps_unlabelled_addresses(self):
        """old list [A, B, C], new [A, C]: C keeps its old address; a new D gets a fresh step."""
        ix = _Ix()
        old = tree_view(ix, ix.tree(["A", "B", "C"]))
        new = tree_view(ix, ix.tree(["A", "C", "D"]), prev=old)
        ao = {r["sub"]: r["addr"] for r in old if r["leaf"]}
        an = {r["sub"]: r["addr"] for r in new if r["leaf"]}
        self.assertEqual((an["A"], an["C"]), (ao["A"], ao["C"]))
        self.assertNotIn(an["D"], ao.values())
        self.assertEqual(tree_view(ix, ix.tree(["A", "C"]))[2]["addr"], "/point:#2")


class _Ix:
    """Minimal index: a root with unlabelled point children whose subtree key is their text."""
    def __init__(self):
        self.by_key, self.children, self.n = {}, {}, 0

    def tree(self, texts):
        self.n += 1
        root = dict(node_key="r%d" % self.n, kind="act", content_key="c", subtree_key="s", segments=[[None, 0, 99]])
        self.by_key[root["node_key"]] = root
        kids = [dict(node_key="r%d.%d" % (self.n, i), parent_key=root["node_key"], kind="point", content_key=t,
                     subtree_key=t, words=t, segments=[[None, i * 10, i * 10 + 5]]) for i, t in enumerate(texts)]
        self.children[root["node_key"]] = kids
        return dict(root_key=root["node_key"])

    def own_words(self, n):
        return n["words"]


if __name__ == "__main__":
    unittest.main()
