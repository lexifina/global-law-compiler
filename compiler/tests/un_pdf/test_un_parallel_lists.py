"""FLAG-20217: bounded FR/ES article lists in columns or with misread labels are notes; bodies stay."""
import unittest
from compiler.frontends.un_pdf import adapter


def starts(text):
    data = text.encode()
    return [s for k, s, *_ in adapter.plan(data, [(1, 0, len(data))]) if k == 'provision']


BODY_FR = ('Sont convenus de ce qui suit\n\n      Chapitre premier.      Objectifs\n'
           '      Article premier.     OBJECTIFS\n\n  Le texte.\n\n      Article 2.  DEFINITIONS\n\n  Le texte.\n'
           '      Article 3.  STATUT\n\n  Le texte.\n')
BODY_ES = ('Han convenido lo siguiente:\n\n          Articulo 1\n     Relacion con el Convenio de Berna\n  Texto.\n'
           '          Articulo 2\n     Ambito de la proteccion\n  Texto.\n          Articulo 3\n     Aplicacion\n  Texto.\n')


class ParallelLists(unittest.TestCase):
    def same_body(self, prefix, body):
        self.assertEqual(starts(prefix + body), [len(prefix.encode()) + s for s in starts(body)])
        self.assertEqual(len(starts(body)), 3)

    def test_two_columns_fr(self):
        toc = ('                 TABLE DES MATItRES\nPrdambule                         Article 4.  Fonds\n'
               '  Chapitre I.      Objectifs              Article 5.  Comptes\n'
               '    Article premier. Objectifs            Article 6.  Budget\n'
               '    Article 2.     Ddfinitions\n    Article 3.     Statut juridique\n'
               '                                         des voix\n\n')
        self.same_body(toc, BODY_FR)

    def test_misread_es_index(self):
        toc = ('           INDICE\n          Preimbulo\n          Articulo I:         Relaci6n con el Convenio de Bcrna\n'
               '          Ariculo 2:          Ambito de la proteccion\n          Arlijmuo 3:         Aplicacion\n'
               '          Articulo I0         Limitaciones\n          Aniculo 5:         Asamblea\n\n'
               '                    Preimbulo\n\nLas Partes Contratantes,\n\n')
        self.same_body(toc, BODY_ES)

    def test_no_restart_keeps_entries(self):
        toc = ('           INDICE\n          Articulo 1:         Tema uno\n          Articulo 2:         Tema dos\n'
               '          Articulo 3:         Tema tres\n')
        self.assertIsNone(adapter.parallel_list(toc.encode(), toc.encode().index(b'\n') + 1))
