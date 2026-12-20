"""FLAG-60127. A stated local docket and an ECLI are different identifiers."""
import unittest

from importlib.util import find_spec
from unittest import SkipTest

if find_spec('compiler.frontends.p6courts') is None:
    raise SkipTest('requires compiler.frontends.p6courts checkout')

from compiler.frontends.p6courts import run


class Docket(unittest.TestCase):
    def published(self, court, number, header):
        rec = run.record(court, dict(decision_id='fixture', file='fixture.txt',
                                    case_number=number, source='Fobbe'))
        out = {}
        run.adapter.emit(out, run.idkeys, 'sample', rec, (header+'\n\nTest.\n').encode())
        return dict(out['decision'][0]['official_ids'])

    def test_local_docket(self):
        for court, number in [('pl-nsa', 'II FSK 123/21'), ('de-bverwg', '3 C 12.21'),
                              ('fr-cass', '21-12.345')]:
            with self.subTest(court=court):
                section = {'pl-nsa': 'UZASADNIENIE', 'de-bverwg': 'Gründe',
                           'fr-cass': 'Sur le moyen unique :'}[court]
                ids = self.published(court, number, number + '\n\n' + section)
                self.assertIn(number, ids.values())
                self.assertNotIn('ecli', ids)

    def test_no_invention(self):
        self.assertFalse(self.published('pl-nsa', '', 'Test'))

    def test_prose_is_not_a_header(self):
        """FLAG-20232: K05 has no identity region in undivided prose."""
        for court, number in [('pl-nsa', 'II FSK 123/21'), ('de-bverwg', '3 C 12.21'),
                              ('fr-cass', '21-12.345')]:
            with self.subTest(court=court):
                ids = self.published(court, number, 'Test.\n\nTest ' + number + ' Test.')
                self.assertNotIn(number, ids.values())
