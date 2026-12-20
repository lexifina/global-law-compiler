"""FLAG-20256: a numerically preceding label is not necessarily earlier."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.taxast') is None:
    raise unittest.SkipTest('requires taxast')
from compiler.frontends.taxast import importer

if not hasattr(importer, "sibling_of_ancestor"):
    raise unittest.SkipTest("requires sibling index (FLAG-20256)")
sibling_of_ancestor = importer.sibling_of_ancestor


class SiblingOrder(unittest.TestCase):
    def detect(self, start, end):
        def item(key, parent, num, lo, hi):
            return dict(id=key, parent=parent, kind='item', num=num,
                        span=dict(start=lo, end=hi))
        ancestor = item('outer', None, 'b', 0, 10)
        parent = item('inner', 'outer', 'iii', 10, 20)
        child = item('target', 'inner', 'c', 40, 60)
        peer = item('peer', 'inner', 'b', start, end)
        lookup = {v['id']: v for v in (ancestor, parent, child, peer)}
        peers = [child, peer]
        if hasattr(importer, 'num_key'):
            peers = {('item', 'a', ord('b')): end}
        return sibling_of_ancestor(child, lookup, {'inner': peers})

    def test_later_number_does_not_explain_earlier_child(self):
        self.assertEqual(self.detect(80, 90), 'outer')

    def test_adjacent_earlier_sibling_explains_child(self):
        self.assertIsNone(self.detect(20, 40))

    @unittest.skipUnless(hasattr(importer, 'num_key'), 'requires ordinal index')
    def test_nondecimal_digits_are_not_decimal_ordinals(self):
        self.assertEqual(importer.num_key('٢'), ('d', 2))
        for label in ('1²', '²', '①', '٣¹'):
            with self.subTest(label=label):
                self.assertIsNone(importer.num_key(label))
                self.assertFalse(importer.successor(label, '2'))
                self.assertFalse(importer.successor('1', label))
