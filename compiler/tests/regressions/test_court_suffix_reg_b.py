"""FLAG-20225: a shorter citation can designate a different article."""
from tlogb_known import known_case
from importlib.util import find_spec
import unittest

_CASES = {
    'test_compound_upper': ('frontends/courts', 'FLAG-20225 FLAG-20233', [
        {'court': 'nl-rvs', 'label': 'artikel 2:33A van de APV'},
        {'court': 'nl-rvs', 'label': 'Artikel 2:33F, tweede lid'},
        {'court': 'nl-crvb', 'label': 'artikel 2:33A van de APV'},
        {'court': 'nl-crvb', 'label': 'Artikel 2:33F, tweede lid'},
    ]),
    'test_latin': ('frontends/courts', 'FLAG-20225 FLAG-20233', [
        {'court': 'ch-bger', 'label': 'Art. 305bis'},
        {'court': 'ch-bger', 'label': 'art. 172ter'},
        {'court': 'ch-bger', 'label': '§ 41bis'},
        {'court': 'ch-bvger', 'label': 'Art. 305bis'},
        {'court': 'ch-bvger', 'label': 'art. 172ter'},
        {'court': 'ch-bvger', 'label': '§ 41bis'},
    ]),
    'test_swiss_upper': ('frontends/courts', 'FLAG-20225 FLAG-20233', [
        {'court': 'ch-bger', 'label': 'art. 7B'},
        {'court': 'ch-bger', 'label': 'art. 10B'},
        {'court': 'ch-bger', 'label': 'art. 16A'},
        {'court': 'ch-bvger', 'label': 'art. 7B'},
        {'court': 'ch-bvger', 'label': 'art. 10B'},
        {'court': 'ch-bvger', 'label': 'art. 16A'},
    ]),
    'test_upper': ('frontends/courts', 'FLAG-20225 FLAG-20233', [
        {'court': 'nl-rvs', 'label': 'artikel 23A'},
        {'court': 'nl-rvs', 'label': 'artikel 1F'},
        {'court': 'nl-crvb', 'label': 'artikel 23A'},
        {'court': 'nl-crvb', 'label': 'artikel 1F'},
    ]),
}



@unittest.skipUnless(find_spec('compiler.frontends.courts'), 'needs courts')
class PrintedSuffix(unittest.TestCase):
    def expect(self, courts, labels):
        from compiler.frontends.courts.families import family, jx
        for court in courts:
            for label, tail in labels:
                with known_case(self, _CASES, court=court, label=label):
                    rows = jx.extract(label + tail, family(court))['citations']
                    self.assertEqual([r['raw'] for r in rows], [label])

    def test_latin(self):
        self.expect(('ch-bger', 'ch-bvger'), [('Art. 305bis', ';'),
                    ('art. 172ter', ';'), ('§ 41bis', ' des Gesetzes;')])

    def test_upper(self):
        self.expect(('nl-rvs', 'nl-crvb'), [('artikel 23A', ';'), ('artikel 1F', ';')])

    def test_controls(self):
        self.expect(('ch-bger', 'ch-bvger'), [('§ 41b', ';'), ('Art. 172 CP', ';')])
        self.expect(('nl-rvs', 'nl-crvb'), [('artikel 5 Algemene', ' wet;'),
                    ('artikel 5', 'Algemene wet;')])

    def test_compound_upper(self):
        self.expect(('nl-rvs', 'nl-crvb'), [('artikel 2:33A van de APV', ';'),
                    ('Artikel 2:33F, tweede lid', ';'), ('artikel 2:33', 'Algemene wet;')])

    def test_swiss_upper(self):
        from compiler.frontends.courts.families import family, jx
        for court in ('ch-bger', 'ch-bvger'):
            for label, tail in [('art. 7B', ' al. 4 LaLCR'), ('art. 10B', ' al. 2 RCI'),
                                ('art. 16A', ' al. 3 RTC')]:
                with known_case(self, _CASES, court=court, label=label):
                    rows = jx.extract(label + tail + ';', family(court))['citations']
                    self.assertTrue(rows[0]['raw'].startswith(label), rows[0]['raw'])
        self.expect(('ch-bger', 'ch-bvger'), [('Art. 172', 'Cpp;')])
