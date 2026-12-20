"""Bound the title of the cited act, independent of target availability."""
from tlogb_known import known_case
from importlib.util import find_spec
import unittest

_CASES = {
    'test_long_title': ('frontends/courts', 'FLAG-20242', [
        {'court': 'nl-rvs', 'label': 'artikel 8:51d van de Algemene wet bestuursrecht'},
        {'court': 'nl-crvb', 'label': 'artikel 8:51d van de Algemene wet bestuursrecht'},
        {'court': 'nl-rvs', 'label': 'artikel 8:54, eerste lid, van de Algemene wet bestuursrecht'},
        {'court': 'nl-crvb', 'label': 'artikel 8:54, eerste lid, van de Algemene wet bestuursrecht'},
        {'court': 'nl-rvs', 'label': 'artikel 8:75 van de Algemene wet bestuursrecht'},
        {'court': 'nl-crvb', 'label': 'artikel 8:75 van de Algemene wet bestuursrecht'},
    ]),
    'test_title_spacing': ('frontends/courts', 'FLAG-20242', [
        {'court': 'nl-rvs', 'label': 'artikel 8:75 van de Algemene wet\n\nbestuursrecht'},
        {'court': 'nl-crvb', 'label': 'artikel 8:75 van de Algemene wet\n\nbestuursrecht'},
        {'court': 'nl-rvs', 'label': 'artikel 8:75 van de Algemene\n\nwet bestuursrecht'},
        {'court': 'nl-crvb', 'label': 'artikel 8:75 van de Algemene\n\nwet bestuursrecht'},
        {'court': 'nl-rvs', 'label': 'artikel 8:75 van de Algemene wet  bestuursrecht'},
        {'court': 'nl-crvb', 'label': 'artikel 8:75 van de Algemene wet  bestuursrecht'},
    ]),
}



@unittest.skipUnless(find_spec('compiler.frontends.courts'), 'needs primary')
class DutchTitle(unittest.TestCase):
    def check(self, label, tail):
        from compiler.frontends.courts.families import family, jx
        for court in ['nl-rvs', 'nl-crvb']:
            with known_case(self, _CASES, court=court, label=label):
                rows = jx.extract(label + tail, family(court))['citations']
                self.assertEqual([r['raw'] for r in rows], [label])

    def test_long_title(self):
        for number in ['8:51d', '8:54, eerste lid,', '8:75']:
            self.check(f'artikel {number} van de Algemene wet bestuursrecht',
                       ' is van toepassing.')

    def test_short_title(self):
        self.check('artikel 8:75 van de Awb', ' is van toepassing.')

    def test_title_spacing(self):
        for title in ['Algemene wet\n\nbestuursrecht', 'Algemene\n\nwet bestuursrecht',
                      'Algemene wet  bestuursrecht']:
            self.check('artikel 8:75 van de ' + title, ' is van toepassing.')
