"""Do not stop inside a printed number or following-articles marker."""
from tlogb_known import known_case
from importlib.util import find_spec
import unittest

_CASES = {
    'test_following': ('frontends/courts', 'FLAG-20246 FLAG-20247', [
        {'court': 'ch-bger', 'label': 'Art. 17ff.'},
        {'court': 'ch-bger', 'label': 'Art. 72ff.'},
    ]),
    'test_latin': ('frontends/courts', 'FLAG-20246 FLAG-20247', [
        {'court': 'nl-rvs', 'label': 'artikel 10bis'},
        {'court': 'nl-rvs', 'label': 'artikel 95ter'},
        {'court': 'nl-rvs', 'label': 'artikelen 250a tot en met 250ter'},
        {'court': 'nl-crvb', 'label': 'artikel 10bis'},
        {'court': 'nl-crvb', 'label': 'artikel 95ter'},
        {'court': 'nl-crvb', 'label': 'artikelen 250a tot en met 250ter'},
    ]),
    'test_letters': ('frontends/courts', 'FLAG-20246 FLAG-20247', [
        {'court': 'ch-bger', 'label': 'Art. 305bis'},
        {'court': 'nl-rvs', 'label': 'artikel 23A'},
    ]),
}



@unittest.skipUnless(find_spec('compiler.frontends.courts'), 'requires primary court front end')
class ClosingToken(unittest.TestCase):
    def check(self, court, labels):
        from compiler.frontends.courts.families import family, jx
        for s in labels:
            with known_case(self, _CASES, court=court, label=s):
                rows = jx.extract(s + ' ', family(court))['citations']
                self.assertEqual([r['raw'] for r in rows], [s])

    def test_latin(self):
        for c in ('nl-rvs', 'nl-crvb'):
            self.check(c, ['artikel 10bis', 'artikel 95ter', 'artikelen 250a tot en met 250ter'])

    def test_following(self):
        self.check('ch-bger', ['Art. 17ff.', 'Art. 72ff.'])

    def test_letters(self):
        self.check('ch-bger', ['Art. 17f', 'Art. 305bis'])
        self.check('nl-rvs', ['artikel 23A', 'artikel 8:69a'])
