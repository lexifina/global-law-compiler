"""A promulgation notice stays an opening after initial capitalization."""
import hashlib
import unittest

from test_global_quote_extent import CASES, absorb
from tlg_expected import known


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class NoticeCase(unittest.TestCase):
    def check(self, word, confidence):
        for key, context in CASES.items():
            for qualifier in ('', 'powszechnej '):
                with self.subTest(context=key, qualifier=qualifier, word=word):
                    lead = (context + '\nW imieniu Rzeczypospolitej Polskiej\n\n').encode()
                    tail = word + ' do ' + qualifier + 'wiadomości:' if word else 'Podpisano.'
                    data = lead + ('Prezydent Rzeczypospolitej Polskiej\n\n' + tail).encode()
                    sha = hashlib.sha256(data).hexdigest()
                    row = dict(tree_id='t', node_key='n', kind='recital',
                               segments=[[sha, 0, len(data)]])
                    hits = absorb.scan_tree([row], {sha: data}.get)
                    self.assertEqual([(h.offset, h.conf) for h in hits if h.cls == 'signature'],
                                     [(len(lead), confidence)])

    def test_controls(self):
        self.check('podaje', 'low')
        self.check('', 'high')

    @known('FLAG-40257')
    def test_initial_capital(self):
        self.check('Podaje', 'low')
