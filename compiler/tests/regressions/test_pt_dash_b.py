"""FLAG-20276: printed addresses in two Portuguese decision sections."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

from tlogb_known import known_case

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


class RomanDash(unittest.TestCase):
    def test_printed_run(self):
        headings = {'pt-sta': '## Sumário', 'pt-stj': '## Fundamentação'}
        expected = {'test_printed_run': ('frontends/courts', 'FLAG-20276',
                                         [dict(court=c) for c in headings])}
        marks = 'I II III IV V VI VII VIII IX X'.split()
        for court, title in headings.items():
            text = title + '\n\n' + '\n\n'.join(m + ' - A decisão foi proferida.' for m in marks)
            raw = text.encode()
            out = {}
            row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
            with TemporaryDirectory() as td:
                adapter.emit(out, court, row, court + '/doc.md', raw, Minter(td + '/r'), 'test')
            paras = {a: n for n in out['node'] if n['kind'] == 'paragraph'
                     for _, a, b, *_ in n['segments']}
            with known_case(self, expected, court=court):
                for mark in marks:
                    pos = raw.index(('\n' + mark + ' -').encode()) + 1
                    self.assertIn(pos, paras)
                    self.assertEqual(paras[pos].get('label_source'), 'text')
                    self.assertIn(paras[pos].get('label_raw'), (mark, mark + ' -'))
