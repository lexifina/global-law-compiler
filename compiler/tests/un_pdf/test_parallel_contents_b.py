"""Parallel compact lists require independent evidence in their own language."""
import unittest

from compiler.frontends.un_pdf import adapter


class ParallelContents(unittest.TestCase):
    def check_list(self, header, entries, body):
        prefix = (header + '\n' + entries + '\n').encode()
        data = prefix + ('The parties agree:\n' + body).encode()
        self.assertEqual([(0, len(prefix))], list(adapter.article_indexes(data)))
        rows = adapter.plan(data, [(1, 0, len(data))])
        self.assertEqual([data.index(s.encode(), len(prefix)) for s in body.splitlines()
                          if s.startswith(('Article ', 'Artículo '))],
                         [a for k, a, *_ in rows if k == 'provision'])
        for suffix in ('', body.replace('Terms', 'Other'), body.replace(' 1\n', ' 4\n').replace('premier.', '2.')):
            self.assertFalse(list(adapter.article_indexes(prefix + suffix.encode())))

    def test_french_parallel(self):
        for heading in ('Table des Mati~res\nPrrambule', 'TABLE DES MATItRES'):
            with self.subTest(heading=heading):
                self.check_list(heading, 'Article premier   Terms\nArticle 2: Scope\nArticle 3: End',
                                'Article premier. Terms\nText.\nArticle 2. Scope\nText.\nArticle 3. End\nText.')

    def test_spanish_parallel(self):
        for heading in ('Indice', 'Índice'):
            with self.subTest(heading=heading):
                self.check_list(heading, 'Artículo 1    Terms\nArtículo 2    Scope\nArtículo 3    End',
                                'Artículo 1\n\n   Terms\nText.\nArtículo 2. Scope\nText.\nArtículo 3. End\nText.')
