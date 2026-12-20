"""Preserve the exact printed prefix of sibling points."""
from tlogb_known import known_case
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')
from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


_CASES = {
    'test_roman': ('frontends/courts', 'FLAG-20271', [
        {'labels': ('(i)', '(ii)', '(iii)')},
        {'labels': ('c.i)', 'c.ii)')},
    ]),
}


class Prefix(unittest.TestCase):
    def test_roman(self):
        for labels in [('(i)', '(ii)', '(iii)'), ('c.i)', 'c.ii)'), ('a)', 'b)')]:
            with known_case(self, _CASES, labels=labels):
                out = {}
                raw = ('ACÓRDÃO\n\nII. Fundamentação\n\n' +
                       '\n\n'.join(label + ' Texto.' for label in labels)).encode()
                row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
                with TemporaryDirectory() as td:
                    adapter.emit(out, 'pt-tc', row, 'pt-tc/doc.txt', raw, Minter(td + '/r'), 'test')
                self.assertEqual(list(labels), [n.get('label_raw') for n in out['node']
                                                if any(raw[l:r].endswith(b'Texto.') for _, l, r, *_ in n['segments'])
                                                and n['kind'] == 'paragraph'])
