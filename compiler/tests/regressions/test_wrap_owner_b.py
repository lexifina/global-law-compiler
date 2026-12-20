"""FLAG-20214: line wrapping must not invalidate a citation's owner."""
from tlogb_known import unchanged
from tlogb_known import known_case
import pytest
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


_CASES = {
    'test_lf': ('frontends/courts', 'FLAG-20214 FLAG-20219', [
        {'court': 'in-sc'},
        {'court': 'br-stj'},
        {'court': 'pt-sta'},
        {'court': 'fr-ce'},
        {'court': 'de-bgh'},
    ]),
    'test_page_furniture': ('frontends/courts', 'FLAG-20214 FLAG-20219', [
        {'locator': 'Section 302'},
        {'locator': 'Section 13'},
        {'locator': 'Article 21'},
    ]),
    'test_space': ('frontends/courts', 'FLAG-20214 FLAG-20219', [
        {'court': 'in-sc'},
    ]),
}


class WrapOwner(unittest.TestCase):
    def emit(self, court, body):
        out = {}
        raw = ('JUDGMENT\nSee ' + body + ' as printed.\n\nThe end.').encode()
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.txt', raw, Minter(td + '/r'), 'test')
        return raw, out

    def check_spans(self, separator):
        for court, wrap in [('in-sc', 'Section 85-B\n(1) of the Act'),
                            ('br-stj', 'art.\n12 do Código'), ('pt-sta', 'artigo\n12 da lei'),
                            ('fr-ce', 'article\n12 de la loi'), ('de-bgh', '§\n12 BGB')]:
            with known_case(self, _CASES, court=court):
                text = wrap.replace('\n', separator)
                raw, out = self.emit(court, text)
                self.assertEqual(len(out.get('reference', [])), 1)
                ref = out.get('reference', [])[0]
                h, a, b = ref['span']
                node = next(n for n in out['node'] if n['node_key'] == ref['from_key'])
                self.assertTrue(any(s == h and i <= a < b <= j for s, i, j, *_ in node['segments']))
                expected = text if court in ('in-sc', 'de-bgh') else text[:text.index('12') + 2]
                self.assertTrue(raw[a:b].decode().startswith(expected))

    def test_space(self):
        self.check_spans(' ')

    def test_lf(self):
        self.check_spans('\n')

    def test_new_paragraph(self):
        for sep in ('\n', '\n\n'):
            raw, out = self.emit('in-sc', 'Section 85-B.' + sep + '(1) New issue')
            self.assertTrue(any(n['kind'] == 'paragraph' and raw[n['segments'][0][1]:].startswith(b'(1) New')
                                for n in out['node']))

    def test_page_furniture(self):
        # FLAG-20219: the instrument suffix crosses a paragraph boundary.
        # Preserve the secure locator; do not absorb page letters in its span.
        for locator in ('Section 302', 'Section 13', 'Article 21'):
            with known_case(self, _CASES, locator=locator):
                raw, out = self.emit('in-sc', locator + ' of the Indian H\n\nA Penal Code')
                spans = [raw[a:b].decode() for r in out.get('reference', [])
                         for _, a, b in [r['span']]]
                self.assertIn(locator, spans)

    @pytest.mark.xfail(unchanged('frontends/courts'), raises=AssertionError, reason='FLAG-20214 FLAG-20219 on 75039bed')
    def test_complete_same_paragraph(self):
        body = 'Section 302 of the Indian Penal Code'
        raw, out = self.emit('in-sc', body)
        self.assertEqual([raw[a:b].decode() for r in out.get('reference', [])
                          for _, a, b in [r['span']]], [body])
