"""A cached occurrence census is insufficient when citation keys arrive later."""
from unittest import TestCase

if __package__:
    from .issuer_gap import compare
else:
    from issuer_gap import compare


class IssuerGap(TestCase):
    empty = [("t1", "layer", 1, 0)]
    issued = [("t1", "layer", 1, 1)]
    citation = [("t1", "p1", "e1")]

    def test_added_pair_with_stable_owners(self):
        counts = compare(self.empty, [], self.issued, self.citation)
        self.assertEqual(counts["only issued"], 1)
        self.assertEqual(counts["gained"], 1)

    def test_changed_layer_cannot_clear(self):
        after = [("t1", "new-layer", 1, 1)]
        counts = compare(self.empty, [], after, self.citation)
        self.assertEqual(counts["owner changed"], 1)
        self.assertFalse(counts["only issued"])

    def test_multiplicity(self):
        before = [("t1", "layer", 2, 2)]
        rows = self.citation * 2
        other = [self.citation[0], ("t1", "p1", "e2")]
        counts = compare(before, rows, before, other)
        self.assertEqual((counts["kept"], counts["lost"], counts["gained"]), (1, 1, 1))
        self.assertEqual(counts["revised"], 1)

    def test_identical_when_reordered(self):
        rows = [("t2", "layer", 1, 0), *self.issued]
        counts = compare(rows, self.citation, reversed(rows), self.citation)
        self.assertEqual(counts["same"], 2)

    def test_missing_and_foreign(self):
        for trees, keys in ((self.issued, []), ([], self.citation), (self.empty * 2, [])):
            with self.assertRaises(ValueError):
                compare(self.empty, [], trees, keys)

    def test_tree_add_and_remove(self):
        counts = compare(self.empty, [], [("t2", "layer", 1, 0)], [])
        self.assertEqual((counts["removed"], counts["added"]), (1, 1))
