"""Singleton labels and sentence controls, from f601662."""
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
