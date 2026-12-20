"""A blank place/date slot in a form is not high-confidence execution."""
import hashlib
import unittest

from compiler.tests.shared import absorb
from tlg_expected import known

LEADS = ('Fait à', 'Donné à', 'Gegeben zu', 'Dado en', 'Dado em',
         'Gedaan te', 'Ditetapkan di', 'Dated at')


def signatures(line):
    raw = ('Article 1. La disposition est applicable au territoire.\n' + line + '\n').encode()
    sha = hashlib.sha256(raw).hexdigest()
    node = dict(kind='provision', segments=[[sha, 0, len(raw)]],
                node_key='n', label_raw='Art. N')
    return [h.conf for h in absorb.scan_tree([node], {sha: raw}.get) if h.cls == 'signature']


class BlankDateline(unittest.TestCase):
    def test_filled(self):
        for lead in LEADS:
            self.assertEqual(signatures(lead + ' X, 12/04/2024.'), ['high'])

    @known('FLAG-40270')
    def test_unfilled(self):
        for lead in LEADS:
            for slot in (' ...., .../.../20...', ' ...., le .../.../20...', ' ,le .'):
                with self.subTest(lead=lead, slot=slot):
                    self.assertEqual(signatures(lead + slot), ['low'])
