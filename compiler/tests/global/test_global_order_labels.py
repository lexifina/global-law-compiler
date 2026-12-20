"""Decision numbering is not a citation to legislation. Operational transfer test."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


BODY = 'Vu l’article 1er bis du code civil.\n'
ORDER = ('Article 1er : Annulation.\n'
         'Article 1er bis : Application de l’article 2 du code civil.\n'
         'Article 1er ter : Renvoi.\n'
         'Article 2 : Notification.')


def family(text):
    jx = frontend('courts.families.jx')
    fr = frontend('courts.families.fam_fr')
    return {c['start'] for c in jx.extract(text, vars(fr))['citations'] if c['type'] == 'leg'}


def pilot(text):
    cites = frontend('p6courts.cites')
    return {a for a, _, _, k, _ in cites.find('fr-cass', text) if k == 'legislation'}


class OrderLabels(unittest.TestCase):
    @known("FLAG-40186")
    def test_order(self):
        for marker in ['DÉCIDE :', 'D E C I D E']:
            text = BODY + marker + '\n' + ORDER
            for scan in (family, pilot):
                with self.subTest(scan=scan.__name__, marker=marker):
                    self.assertEqual(scan(text), {text.index('article 1er bis'), text.index('article 2')})

    def test_quoted_legislation(self):
        text = 'Le code dispose : «\n' + ORDER + '\n».'
        for scan in (family, pilot):
            with self.subTest(scan=scan.__name__):
                self.assertEqual(scan(text), {text.index(s) for s in
                                 ('Article 1er :', 'Article 1er bis', 'Article 1er ter', 'Article 2', 'article 2')})

    def test_line_start_external(self):
        text = BODY + 'DÉCIDE :\nArticle 2 du code civil applicable.'
        for scan in (family, pilot):
            with self.subTest(scan=scan.__name__):
                self.assertEqual(scan(text), {text.index('article'), text.index('Article')})
