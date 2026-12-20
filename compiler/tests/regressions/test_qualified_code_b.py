"""FLAG-20195. The jurisdiction is part of the cited title."""
import unittest
from importlib.util import find_spec
from unittest import SkipTest

if find_spec('compiler.frontends.p6courts') is None:
    raise SkipTest('requires compiler.frontends.p6courts checkout')

from compiler.frontends.p6courts import cites, resolve


class QualifiedTitle(unittest.TestCase):
    def read(self, title):
        text = 'article 6 du code ' + title + '.'
        [(start, end, _, kind, _)] = cites.find('fr-cass', text)
        return resolve.resolve('fr-cass', kind, text[start:end])[1]

    def test_local_procedure(self):
        for suffix in ('de la Polynésie française', 'de Polynésie Française',
                       'de la Nouvelle-Calédonie', 'de Nouvelle-Calédonie'):
            with self.subTest(suffix=suffix):
                self.assertNotRegex(self.read('de procédure civile ' + suffix),
                                    r'index fr codes/code-de-procedure-civile(?![-\w])')

    def test_foreign(self):
        self.assertNotRegex(self.read('civil belge'), r'index fr codes/code-civil(?![-\w])')

    def test_known_titles(self):
        self.assertIn('index fr codes/code-du-travail-maritime', self.read('du travail maritime'))
        self.assertIn('index fr codes/code-de-procedure-civile', self.read('de procédure civile'))

    def test_other_foreign_titles(self):
        for suffix in ('allemand', 'italien', 'espagnol', 'du Québec',
                       'marocain', 'tunisien', 'algérien', 'portugais'):
            with self.subTest(suffix=suffix):
                self.assertNotRegex(self.read('civil ' + suffix),
                                    r'index fr codes/code-civil(?![-\w])')

    def test_overseas_labour(self):
        for suffix in ("d'outre-mer", 'd’outre-mer'):
            with self.subTest(suffix=suffix):
                self.assertNotRegex(self.read('du travail ' + suffix),
                                    r'index fr codes/code-du-travail(?![-\w])')
        self.assertIn('index fr codes/code-du-travail;', self.read('du travail'))
