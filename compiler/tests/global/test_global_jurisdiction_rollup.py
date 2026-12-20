"""A blank collection token does not erase explicit jurisdiction evidence."""
import hashlib
import unittest

from test_global_quote_extent import CASES, MARKERS, absorb, known


def fixture(context, marker, jur, unit=''):
    kind, label, cls = marker
    raw = (context + ' is the expression printed in the earlier version of the rule.\n'
           'The amendment applies.\n' + label + '\nThe claim fails.').encode()
    sha = hashlib.sha256(raw).hexdigest()
    row = dict(tree_id='T', kind=kind, node_key='n', segments=[[sha, 0, len(raw)]],
               ext=dict(jur=jur, unit=unit))
    return absorb.scan_tree([row], {sha: raw}.get)


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class JurisdictionEvidence(unittest.TestCase):
    def test_preserve_unit(self):
        for cc in ('BE', 'CH', 'EU', 'UN'):
            for marker in MARKERS:
                hits = fixture('Article 1', marker, cc, cc + '-source')
                self.assertEqual([(h.unit, h.cls) for h in hits], [(cc + '-source', marker[2])])

    @known('FLAG-40267')
    def test_blank_unit_explicit_jurisdiction(self):
        for name, context in CASES.items():
            for cc in ('BE', 'CH', 'EU', 'UN'):
                for marker in MARKERS:
                    with self.subTest(name=name, cc=cc, marker=marker[1]):
                        hits = fixture(context, marker, cc)
                        self.assertEqual([(h.unit, getattr(h, 'jur', ''), h.cls) for h in hits],
                                         [('', cc, marker[2])])
