"""A terminal order is not a continuation of the court's reasoning."""
from importlib.util import find_spec
from tempfile import TemporaryDirectory
import unittest

if find_spec('compiler.frontends.courts') is None:
    raise unittest.SkipTest('requires courts checkout')

from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


class OrderBoundary(unittest.TestCase):
    def roles(self, court, text, target):
        out = {}
        raw = text.encode()
        at = raw.index(target.encode())
        row = dict(decision_id='doc', source='snapshot commit ' + 'a' * 40)
        with TemporaryDirectory() as td:
            adapter.emit(out, court, row, court + '/doc.txt', raw, Minter(td + '/r'), 'test')
        return {n['kind'] for n in out['node'] for _, a, b, *_ in n['segments'] if a <= at < b}

    def test_articles(self):
        body = 'Vu la demande ;\nConsidérant que la demande doit être rejetée ;\n'
        for cue in ('D E C I D E :\n', ''):
            with self.subTest(cue=cue):
                text = body + cue + 'Article 1er : La requête est rejetée.\nArticle 2 : La présente décision sera notifiée.'
                for item in ('Article 1er', 'Article 2'):
                    self.assertIn('operative_part', self.roles('fr-ce', text, item))
        self.assertNotIn('operative_part', self.roles('fr-ce', body + 'Article 2 : extrait cité.', 'Article 2'))

    def test_quoted_or_unconfirmed(self):
        body = 'Considérant les extraits suivants :\n'
        pair = 'Article 1er : La requête est rejetée.\nArticle 2 : La présente décision sera notifiée.'
        for excerpt in ('«\n' + pair + '\n»', 'Article 1er : extrait.\nArticle 2 : suite.',
                        pair.replace('Article 2', 'Article 4')):
            self.assertNotIn('operative_part', self.roles('fr-ce', body + excerpt, 'Article 1er'))

    def test_articles_after_unmarked_reasons(self):
        for notice, lead in (('sera', 'Vu la demande ;\nLa mesure est légale ;'),
                             ('sra', 'Vu la demande ;\nConsidérant que la mesure est légale ;')):
            with self.subTest(notice=notice):
                text = (lead + '\nArticle 1er : La requête est rejetée.\n'
                        'Article 2 : La présente décision ' + notice + ' notifiée.')
                self.assertIn('operative_part', self.roles('fr-ce', text, 'Article 1er'))
                self.assertNotIn('operative_part', self.roles('fr-ce', text.replace(
                    'La requête est rejetée.', 'Extrait du texte.'), 'Article 1er'))

    def test_joined_notice(self):
        body = ('Vu la demande ;\nConsidérant que la demande est fondée ;\n'
                'Article 1er : Le jugement est annulé.\n'
                'Article 2 : La décision est annulée.\n'
                'Article 3 : La présente décisionsera notifiée.')
        for item in ('Article 1er', 'Article 2', 'Article 3'):
            self.assertIn('operative_part', self.roles('fr-ce', body, item))
        gap = body.replace('Article 2', 'Article 4')
        self.assertNotIn('operative_part', self.roles('fr-ce', gap, 'Article 1er'))
