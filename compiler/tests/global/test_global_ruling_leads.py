"""An operative citation is not a new article in the gazette carrier."""
import hashlib
import unittest

from test_global_quote_extent import CASES, absorb
from tlg_expected import known


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class RulingLeads(unittest.TestCase):
    def check(self, ruling):
        for key, context in CASES.items():
            for label, subject in [('173-177', 'ustawy z dnia 10 września 1999 r.'),
                                   ('2', 'oraz art. 7 ust. 1 pkt 2 ustawy'),
                                   ('32', 'Protokołu nr 4'),
                                   ('14o', '§ 1 ustawy z dnia 29 sierpnia 1997 r.')]:
                with self.subTest(context=key, label=label):
                    lead = context + '\n\norzeka:\n\n'
                    tail = ' ' + subject + ' jest zgodny z Konstytucją.' if ruling else '. Przepisy końcowe.'
                    line = 'Art. ' + label + tail
                    data = (lead + line).encode()
                    sha = hashlib.sha256(data).hexdigest()
                    row = dict(tree_id='t', node_key='n', kind='unparsed',
                               segments=[[sha, 0, len(data)]])
                    hits = absorb.scan_tree([row], {sha: data}.get)
                    self.assertEqual([h.offset for h in hits if h.cls == 'provision'
                                      and h.conf in ('high', 'root')],
                                     [] if ruling else [len(lead.encode())])

    def test_new_article(self):
        self.check(False)

    @known('FLAG-40258')
    def test_subject_of_ruling(self):
        self.check(True)
