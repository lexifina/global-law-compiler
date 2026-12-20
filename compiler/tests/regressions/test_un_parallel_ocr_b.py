"""Explicit multilingual indexes and damaged body labels are separate cases."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


def starts(text):
    data = text.encode()
    return [s for k, s, *_ in adapter.plan(data, [(1, 0, len(data))]) if k == 'provision']


class ParallelIndexes(unittest.TestCase):
    def check_body(self, prefix, label):
        body = ''.join(f'{label} {n}\nTema {n}\nThe parties shall supply information.\n\n'
                       for n in range(1, 6))
        self.assertEqual([len(prefix.encode()) + s for s in starts(body)], starts(prefix + body))
        self.assertEqual(len(starts(body)), 5)

    def test_indice(self):
        self.check_body('INDICE\nPreimbulo\nArticulo I: Tema 1\nAriculo 2: Tema 2\n'
                        'Arliculo 3: Tema 3\nArticulo 4: Tema 4\nArticulo 5: Tema 5\n'
                        'Preimbulo\nLos Estados partes convienen en lo siguiente:\n', 'Articulo')

    def test_parallel_columns(self):
        self.check_body('TABLE DES MATItRES\nChapitre premier. Objet\n' + ''.join(
            f'Article {i}. Tema {i}                              Article {i+5}. Dispositions\n'
            for i in range(1, 6)) + '\nPréambule\nLes parties sont convenues de ce qui suit :\n',
            'Article')

    def test_without_list(self):
        self.check_body('', 'Articulo')
        self.check_body('', 'Article')


class DamagedBody(unittest.TestCase):
    def test_mixed_script_body(self):
        prefix = ('Table des matières\nArticle 1 - Objet\nArticle 2 - Portée\n'
                  'Article 3 - Définitions\nArticle 4 - Assistance\nArticle 5 - Durée\n\n'
                  'Article 1\nObjet\nTexte applicable.\nArticle 2\nPortée\nTexte applicable.\n'
                  'Article 3\nDéfinitions\nTexte applicable.\n')
        body = 'Ar t i \u04411e 4\nAssistance\nTexte applicable.\nArticle 5\nDurée\nTexte applicable.\n'
        self.assertIn(len(prefix.encode()), starts(prefix + body))


class StaggeredIndexes(unittest.TestCase):
    """Interrupt the column or damage a label before the corroborated restart."""

    def assert_restart(self, prefix, body):
        expected = [len(prefix.encode()) + p for p in starts(body)]
        self.assertGreaterEqual(len(expected), 3)
        self.assertEqual(expected, starts(prefix + body))

    def test_right_column_only(self):
        prefix = ('TABLE DES MATItRES\nChapitre premier. Objet\n'
                  'Article 1. Objectifs                      Article 6. Comptes\n'
                  '                                          Article 7. Durée\n'
                  'Article 2. Objet                          Article 8. Portée\n'
                  'Article 3. Annexe                         Article 9. Fonds\n'
                  'Article 4. Accord                         Article 10. Clôture\n'
                  'Article 5. Note\nPréambule\nLes parties conviennent :\n')
        body = ''.join(f'Article {i}. {title}\nTexte applicable.\n\n' for i, title in
                       enumerate(('OBJECTIFS', 'Objet', 'Annexe', 'Accord', 'Note'), 1))
        self.assert_restart(prefix, body)

    def test_broken_label_before_restart(self):
        prefix = ('INDICE\nPreimbulo\nArticulo I: Acuerdo de Bcrna\nArticulo 2: Objeto\n'
                  'Articulo 3: Fondo\nArlijmuo 4: Alcance\nArticulo 5: Ley\n'
                  'Preimbulo\nLas partes convienen en lo siguiente:\n')
        body = ''.join(f'Articulo {i}\n{title}\nTexto aplicable.\n\n' for i, title in
                       enumerate(('Acuerdo de Berna', 'Objeto', 'Fondo', 'Alcance', 'Ley'), 1))
        self.assert_restart(prefix, body)
