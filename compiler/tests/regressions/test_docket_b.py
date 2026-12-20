"""FLAG-20277: docket and reporter prefixes are not paragraph addresses."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

from tlogb_known import known_case

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


class Docket(unittest.TestCase):
    def test_prefixes(self):
        examples = {'ch-bger': '107 Ia 72 consid. 2', 'cz-ns': '8 Tdo 203/2015-24',
                    'cz-us': 'III. ÚS 336/96', 'de-bgh': '2 ARs 84/06'}
        expected = {'test_prefixes': ('frontends/courts', 'FLAG-20277',
                                      [dict(court=c) for c in examples])}
        for court, citation in examples.items():
            raw = ('1. Text.\n\n' + citation + '\n\n2. Text.').encode()
            out = {}
            row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
            with TemporaryDirectory() as td:
                adapter.emit(out, court, row, court + '/doc.md', raw, Minter(td + '/r'), 'test')
            starts = {a: n for n in out['node'] if n['kind'] == 'paragraph'
                      for _, a, b, *_ in n['segments']}
            self.assertEqual(starts[0]['label_raw'], '1.')
            self.assertEqual(starts[raw.index(b'2. Text.')]['label_raw'], '2.')
            pos = raw.index(citation.encode())
            with known_case(self, expected, court=court):
                if pos in starts:
                    self.assertNotEqual(starts[pos].get('label_source'), 'text')
