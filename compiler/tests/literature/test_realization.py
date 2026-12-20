"""FRBR/ELI levels: version or language changes need not change local words."""
import unittest

from compiler.ids.keys import pexpr_key, rendition_key, text_key
from compiler.ids.registry import Registry


class Realization(unittest.TestCase):
    def test_same_numeral_in_parallel_versions(self):
        ledger = Registry()
        # Upstream has already distinguished three document expressions.
        expressions = [ledger.mint('expression', 'first_seen', 1)
                       for _ in ('en-2020', 'fr-2020', 'en-2021')]
        versions = [('10', expressions[0]), ('10', expressions[1]),
                    ('10', expressions[2])]
        self.assertEqual(len({pexpr_key(t) for t, _ in versions}), 1)
        components = [(text_key(b'10'), 'fixture@1')]
        renderings = {rendition_key(e, 'plain_text', components)
                      for _, e in versions}
        self.assertEqual(len(renderings), 3)
        self.assertTrue(renderings.isdisjoint(
            rendition_key(e, 'publisher_structured', components)
            for _, e in versions))
