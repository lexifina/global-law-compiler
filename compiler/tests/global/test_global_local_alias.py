"""A holding-local act identifier is not a global locator."""
import unittest
from compiler.ids import crosswalk, registry


class LocalAlias(unittest.TestCase):
    def test_issuer_is_not_scheme(self):
        r = registry.Registry()
        cw = crosswalk.Crosswalk(r)
        local = 'act-17'
        expected = {}
        for issuer in ('federal', 'state', 'city', 'union', 'court'):
            work = r.mint('work', 'test', 1)
            expected[issuer] = work
            ev = {'scheme': 'fixture', 'value': issuer}
            cw.add_alias(crosswalk.alias(issuer, 'shared_id', local, work, ev, shared=True))
            cw.add_alias(crosswalk.alias(issuer, issuer, local, work, ev))
        many = cw.lookup('shared_id', local)
        self.assertEqual('ambiguous', many['outcome'])
        self.assertEqual(set(expected.values()), set(many['targets']))
        for row, target in expected.items():
            one = cw.lookup(row, local)
            self.assertEqual('resolved', one['outcome'])
            self.assertEqual([target], one['targets'])
