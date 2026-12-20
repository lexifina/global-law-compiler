"""A foreign court needs both the provision and the edition, not a tree address."""
import unittest

from compiler.ids import crosswalk, registry
from test_global_adjacent_quotes import CASES


class EditionPair(unittest.TestCase):
    def test_j3_cites_parallel_texts(self):
        for label in CASES.values():
            reg = registry.Registry()
            cw = crosswalk.Crosswalk(reg)
            printed = '\u202b' + label + '\u202c'
            pairs = {}
            for issuer in ('treaty', 'foreign_code'):
                p = reg.mint('provision', 'fixture', 1)
                evidence = {'scheme': 'fixture', 'value': printed}
                for scheme in ('printed', issuer):
                    cw.add_alias(crosswalk.alias(issuer, scheme, printed, p, evidence, shared=True))
                for language in ('fr', 'ar'):
                    name = issuer + '_' + language
                    for start, end in [('2023-01-01', '2024-02-29'), ('2024-03-01', None)]:
                        x = reg.mint('expression', 'fixture', 1)
                        cw.add_alias(crosswalk.alias(issuer, name, printed, x, evidence,
                                                     start, end, shared=True))
                        pairs[name, start] = p, x
            self.assertEqual(cw.lookup('printed', printed)['outcome'], 'ambiguous')
            self.assertEqual(len(set(pairs.values())), 8)
            for (scheme, start), pair in pairs.items():
                with self.subTest(label=label, scheme=scheme, start=start):
                    day = '2024-02-29' if start == '2023-01-01' else start
                    issuer = scheme.rsplit('_', 1)[0]
                    self.assertEqual(cw.lookup(issuer, printed, day)['targets'], [pair[0]])
                    self.assertEqual(cw.lookup(scheme, printed, day)['targets'], [pair[1]])
                    self.assertEqual(cw.lookup(scheme, printed)['outcome'], 'ambiguous')
                    self.assertEqual(cw.lookup(scheme, printed, '2022-12-31')['outcome'], 'missing')
