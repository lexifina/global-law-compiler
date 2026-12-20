"""Court paragraphs: numeric cross-citations and layout-only blocks (V4)."""
from tlogb_known import known_case
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


_CASES = {
    'test_reporter_wrap': ('frontends/courts', 'FLAG-20253 FLAG-20254', [
        {'separator': '\n'},
        {'separator': '\n\n'},
    ]),
    'test_standalone_layout': ('frontends/courts', 'FLAG-20253 FLAG-20254', [
        {'court': 'de-bgh'},
        {'court': 'br-stj'},
    ]),
}


class PrintedBlocks(unittest.TestCase):
    def paragraphs(self, court, text):
        out = {}
        raw = ('JUDGMENT\n\n' + text + '\n\n4. End.').encode()
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.txt', raw, Minter(td + '/r'), 'test')
        paragraphs = [''.join(raw[a:b].decode() for _, a, b, *_ in n['segments']).strip()
                      for n in out['node'] if n['kind'] == 'paragraph']
        self.assertIn('4. End.', paragraphs)
        return paragraphs

    def test_numbered_reason(self):
        for court in ('ch-bger', 'de-bgh', 'br-stj'):
            with known_case(self, _CASES, court=court):
                self.assertIn('2.1 Absatz.', self.paragraphs(court, '1. Text.\n2.1 Absatz.'))

    def test_reporter_wrap(self):
        for separator in (' ', '\n', '\n\n'):
            with known_case(self, _CASES, separator=separator):
                text = '1.4. Vgl. BGE 136 II 489 E. 3.3 S. 495; 132 II 342 E.' + separator + '2.1 S. 346.'
                p = self.paragraphs('ch-bger', text)
                self.assertFalse(any(s.startswith('2.1 S.') for s in p), p)

    def test_standalone_layout(self):
        for court, token in [('de-bgh', '-3-'), ('br-stj', '<br>')]:
            with known_case(self, _CASES, court=court):
                p = self.paragraphs(court, '1. Text.\n\n' + token + '\n\n2. Text.')
                self.assertIn('2. Text.', p)
                self.assertNotIn(token, p)
