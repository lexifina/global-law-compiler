"""Operational recall: preserve printed endpoints even without a resolved target."""
from tlogb_known import known_case
from importlib.util import find_spec
import unittest


_CASES = {
    'test_number_primary': ('frontends/courts', 'FLAG-20238 FLAG-20239', [
        {'label': 'Medida Provisória nº 2.164-41'},
        {'label': 'Medida Provisória n.º 2.076-32/2000'},
        {'label': 'MEDIDA PROVISÓRIA 2.200-2/2001'},
    ]),
    'test_number_secondary': ('frontends/courts2', 'FLAG-20238 FLAG-20239', [
        {'label': 'Medida Provisória nº 2.164-41'},
        {'label': 'Medida Provisória n.º 2.076-32/2000'},
        {'label': 'MEDIDA PROVISÓRIA 2.200-2/2001'},
    ]),
}


class Transfer(unittest.TestCase):
    def check_br(self, extract):
        for label, tail in [('Medida Provisória nº 2.164-41', ';'),
                            ('Medida Provisória n.º 2.076-32/2000', ';'),
                            ('MEDIDA PROVISÓRIA 2.200-2/2001', ';'),
                            ('Medida Provisória 123/2001', ' - texto')]:
            with known_case(self, _CASES, label=label):
                self.assertEqual(extract(label + tail), [label])

    @unittest.skipUnless(find_spec('compiler.frontends.courts'), 'needs primary')
    def test_number_primary(self):
        from compiler.frontends.courts.families import family, jx
        self.check_br(lambda s: [v['raw'] for v in jx.extract(s, family('br-stj'))['citations']])

    @unittest.skipUnless(find_spec('compiler.frontends.courts2'), 'needs secondary')
    def test_number_secondary(self):
        from compiler.frontends.courts2 import citepat
        self.check_br(lambda s: [s[a:b] for _, a, b in citepat.find('br-tst', s)])

    @unittest.skipUnless(find_spec('compiler.frontends.courts_repo'), 'needs repository courts')
    def test_arabic_article(self):
        # Install mutates process-wide court and emission registries. Isolate it.
        import subprocess
        import sys
        import json
        code = '''
from compiler.frontends.courts_repo import run
import json
run.install()
s = 'تطبق المادة 215 من القانون.'
print(json.dumps([s[i:j] for k,i,j in run.citepat.find('lb-repo-civil-appeal', s) if k == 'leg']))
'''
        rows = json.loads(subprocess.check_output([sys.executable, '-B', '-c', code]))
        self.assertTrue(any(v.startswith('المادة 215') for v in rows), rows)
