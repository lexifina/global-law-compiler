"""Repeated chapter labels do not identify cited articles inside a chapter."""
import unittest

from compiler.ids import crosswalk, registry
from test_global_adjacent_quotes import CASES


class ColonCitation(unittest.TestCase):
    def test_shared_chapter_and_two_distinct_citations(self):
        for context, label in CASES.items():
            with self.subTest(context=context):
                reg = registry.Registry()
                cw = crosswalk.Crosswalk(reg)
                targets = {}
                for article in ('8:1', '8:2'):
                    provision = reg.mint('provision', 'fixture', 1)
                    expression = reg.mint('expression', 'fixture', 1)
                    targets[article] = provision, expression
                    for scheme, text, key in (
                            ('label', 'Artikel 8', provision), ('locator', article, provision),
                            ('edition', article, expression)):
                        cw.add_alias(crosswalk.alias('code', scheme, text, key,
                                                     {'scheme': 'fixture', 'value': label}, shared=True))
                self.assertEqual(cw.lookup('label', 'Artikel 8')['outcome'], 'ambiguous')
                for article, (p, x) in targets.items():
                    self.assertEqual(cw.lookup('locator', article)['targets'], [p])
                    self.assertEqual(cw.lookup('edition', article)['targets'], [x])
                for scheme in ('locator', 'edition'):
                    self.assertEqual(cw.lookup(scheme, '8:73')['outcome'], 'missing')
