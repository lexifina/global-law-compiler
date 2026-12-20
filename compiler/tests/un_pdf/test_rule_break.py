"""FLAG-20234–7. A conservative explicit gap is better than false ownership."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Boundaries(unittest.TestCase):
    def check(self, insert, target, trigger=6):
        text = b''
        for i in range(1, 11):
            text += f'Article {i}\n'.encode()
            if i == trigger:
                pos = len(text) + insert.index(target)
                text += insert
            text += b'\nEach State shall give effect to Article 4 of this Treaty.\n\n'
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        kind, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
        self.assertTrue(any(k == "provision" for k, *_ in rows))
        self.assertFalse(kind == 'provision' and info[1] == trigger, rows)

    def test_rules(self):
        self.check(b'\nREGLAMENTO\n\nINDICE\nRegla 1. Registro\nRegla 2. Solicitud\n\nRegla 1\nRegistro\nEl registro sera publico.\n\nRegla 2\nSolicitud\nToda solicitud sera escrita.\n', b'El registro')

    def test_attached_regulations(self):
        for title, index, lead in [
            ('REGULATIONS UNDER THE PATENT LAW TREATY', 'TABLE OF CONTENTS', 'Rule'),
            ("REPGLEMENT D'EXICUTION DU TRAITE SUR LE DROIT DES BREVETS", 'TABLE DES MATIERES', 'R~gle'),
            ('RÈGLEMENT', 'TABLE DES MATIÈRES', 'Règle'),
            ('REGLAMENTO DEL TRATADO SOBRE EL DERECHO DE PATENTES', 'INDICE', 'Regla')]:
            for prefix, contents, expected in [('', index, 'unparsed'), ('See ', index, 'provision'),
                                               ('', 'OTHER MATTERS', 'provision')]:
                with self.subTest(title=title, prefix=prefix, contents=contents):
                    data = (f'Article 1\nParties agree.\nArticle 2\nThis treaty shall apply.\n\n'
                            f'    {prefix}{title}\n\n\n    {contents}\n\n    {lead} 1   A title\n\n'
                            f'    {lead} 2   Another title\n').encode()
                    rows = list(adapter.plan(data, [(1, 0, len(data))]))
                    self.assertEqual(rows[-1][0], expected)
                    self.assertEqual(rows[-1][2], len(data))

    def test_secondary_series(self):
        for title, index, word, printed, tail in [
                ('REGULATIONS', 'TABLE OF CONTENTS', 'Rule', 'Rule', 'AGREED STATEMENTS BY THE CONFERENCE'),
                ('REPGLEMENT', 'TABLE DES MATIERES', 'R~gle', 'Rgle', 'DtCLARATIONS COMMUNES DE LA CONFERENCE'),
                ('REGLAMENTO', 'INDICE', 'Regla', 'Regla', 'DECLARACIONES CONCERTADAS POR LA CONFERENCIA')]:
            for broken in (False, True):
                with self.subTest(title=title, broken=broken):
                    pre = ('Article 1\nEach State agrees.\nArticle 2\nThe treaty applies.\n'
                           f'{title}\n\n{index}\n{word} 1 Registration\n{word} 2 Scope\n\n')
                    data = (pre + f'{printed} 1. Registration\nThe registry shall apply\n'
                            f'{printed} 2.4) to this matter.\n{printed} {3 if broken else 2}\nScope\n'
                            f'This provision applies.\n{tail}\n1. The Conference agrees.\n').encode()
                    rows = adapter.plan(data, [(1, 0, len(data))])
                    self.assertEqual(b''.join(data[s:e] for _, s, e, *_ in rows), data)
                    provisions = [r for r in rows if r[0] == 'provision']
                    self.assertEqual([r[3][1] for r in provisions], [1, 2] * (1 if broken else 2))
                    if not broken:
                        self.assertNotEqual(provisions[1][4], provisions[2][4])
                        self.assertEqual(provisions[2][1], len(pre.encode()))
                        self.assertEqual(provisions[3][2], data.index(tail.encode()))
                        self.assertEqual(rows[-1][0], 'unparsed')
