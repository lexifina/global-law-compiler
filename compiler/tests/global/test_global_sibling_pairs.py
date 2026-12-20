"""A printed alphabetic sibling needs both its issuer and its exact letter."""
import unittest
from compiler.ids import crosswalk, registry
from test_global_adjacent_quotes import CASES


def siblings(context, size):
    reg = registry.Registry()
    book = crosswalk.Crosswalk(reg)
    pairs = {}
    for level in ('national', 'municipal'):
        for letter in 'hıij':
            name = context + ' ' + letter * size + ')'
            p, x = (reg.mint(kind, 'fixture', 1) for kind in ('provision', 'expression'))
            pairs[level, name] = p, x
            for scheme, target in [('printed', p), (level, p), (level + '_edition', x)]:
                book.add_alias(crosswalk.alias(level, scheme, name, target,
                                               {'scheme': 'fixture', 'value': name}, shared=True))
    return book, pairs


class SiblingPairs(unittest.TestCase):
    def test_issuer_preserves_exact_siblings(self):
        for context in CASES.values():
            for size in (1, 2, 3):
                book, pairs = siblings(context, size)
                self.assertEqual(len(set(pairs.values())), 8)
                for (level, name), (p, x) in pairs.items():
                    with self.subTest(context=context, size=size, level=level, name=name):
                        self.assertEqual(book.lookup('printed', name)['outcome'], 'ambiguous')
                        self.assertEqual(book.lookup(level, name)['targets'], [p])
                        self.assertEqual(book.lookup(level + '_edition', name)['targets'], [x])
