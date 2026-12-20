"""A singleton opens a provision; a formal adoption block closes one."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


def provisions(text):
    data = text.encode()
    return [data[a:b].decode() for kind, a, b, *_ in adapter.plan(data, [(1, 0, len(data))])
            if kind == 'provision']


class Boundaries(unittest.TestCase):
    def test_single(self):
        for label in ('Single article', 'Sole article', 'Article unique', 'Artículo único', 'Articolo unico'):
            with self.subTest(label=label):
                rows = provisions(label + '\nEach party shall report on the application of the agreement.\n')
                self.assertEqual(len(rows), 1)
                self.assertTrue(rows[0].startswith(label))

    def test_single_mention(self):
        self.assertFalse(provisions('Single article references are listed in the explanatory note.\n'))

    def test_close(self):
        body = ''.join(f'Article {i}\nLes parties transmettent les informations requises.\n' for i in (1, 2, 3))
        for line in ('ADOPTIE par la dix-huiti~me Conf6rence', 'ADOPTÉE par la dix-huitième Conférence',
                     'EN FOI DE QUOI les parties ont signé'):
            with self.subTest(line=line):
                rows = provisions(body + line + '\nSignatures\nRESERVATIONS AND DECLARATIONS\n')
                self.assertEqual(len(rows), 3)
                self.assertNotIn('RESERVATIONS', rows[-1])
                self.assertNotIn(line, rows[-1])

    def test_internal(self):
        text = ''.join(f'Article {i}\nLes parties doivent notifier toute décision\n' for i in (1, 2, 3))
        tail = 'adoptée par la commission au cours des débats.'
        self.assertIn(tail, provisions(text + tail + '\n')[-1])
