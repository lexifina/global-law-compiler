"""FLAG-20221/20222: a paragraph letter changes a printed locator."""
from tlogb_known import known_case
from importlib.util import find_spec
import unittest


def tst(text):
    from compiler.frontends.courts2.citepat import find
    return [text[start:end] for kind, start, end in find('br-tst', text)
            if kind == 'leg']


def stj(text):
    from compiler.frontends.courts.families import family, jx
    return [r['raw'] for r in jx.extract(text, family('br-stj'))['citations']]


_CASES = {
    'test_stj': ('frontends/courts', 'FLAG-20221 FLAG-20222', [
        {'label': 'artigo 896, §1º-A'},
        {'label': 'art. 896, §§ 1.º-A'},
        {'label': 'arts. 33 e 35, § 2º-B'},
    ]),
    'test_tst': ('frontends/courts2', 'FLAG-20221 FLAG-20222', [
        {'label': 'artigo 896, §1º-A'},
        {'label': 'art. 896, §§ 1.º-A'},
        {'label': 'arts. 33 e 35, § 2º-B'},
    ]),
}


class PrintedOrdinal(unittest.TestCase):
    def exercise(self, extract):
        for label in ('artigo 896, §1º-A', 'art. 896, §§ 1.º-A',
                      'arts. 33 e 35, § 2º-B', 'art. 896-A, § 1º'):
            with known_case(self, _CASES, label=label):
                self.assertEqual(extract(label + ';'), [label])
        label = 'art. 896, § 1º'
        self.assertEqual(extract(label + '-Adicional'), [label])

    @unittest.skipUnless(find_spec('compiler.frontends.courts2'), 'needs courts2')
    def test_tst(self):
        self.exercise(tst)

    @unittest.skipUnless(find_spec('compiler.frontends.courts'), 'needs courts')
    def test_stj(self):
        self.exercise(stj)


if __name__ == '__main__':
    unittest.main()
