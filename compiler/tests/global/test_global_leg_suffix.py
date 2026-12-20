"""Don't propose a shorter section as the entire legislative address.
Unknown forms may abstain. A sentence stop is not a dotted child.
"""
import unittest
from tlg_expected import known

try:
    from compiler.frontends.courts.families import fam_fr, jx
except ModuleNotFoundError as error:
    if error.name not in ('compiler.frontends.courts', 'compiler.frontends.courts.families'):
        raise
    jx = None


from importlib.util import find_spec
if jx and find_spec("compiler.frontends.courts.families.fam_in"):
    from compiler.frontends.courts.families import fam_in
else:
    fam_in = None


def candidates(family, words):
    text = '判 «' + words + '»'
    return [text[c['start']:c['end']] for c in jx.citations(text, family.leg, family.case)
            if c['type'] == 'leg']


@unittest.skipIf(jx is None, 'needs judicial families overlay')
class Address(unittest.TestCase):
    def test_controls(self):
        for f, label in ((fam_fr, 'article 12 bis'), (fam_fr, 'article 12-1'),
                         (fam_in, 'Section 12A'), (fam_in, 'Article 19(1)(g)'),
                         (fam_in, 'Section 12')):
            with self.subTest(label=label):
                if f is None:
                    self.skipTest("needs India family")
                self.assertEqual(candidates(f, label + '.'), [label])

    @unittest.skipIf(fam_in is None, "needs India family")
    @known("FLAG-40167")
    def test_not_parent(self):
        for label in ('Article 12.1', 'Article 12 bis'):
            with self.subTest(label=label):
                self.assertIn(candidates(fam_in, label), ([], [label]))

    @unittest.skipIf(fam_in is None, "needs India family")
    def test_hyphens(self):
        for label in ('Section 12-A', 'Article २१-क'):
            with self.subTest(label=label):
                self.assertIn(candidates(fam_in, label), ([], [label]))
