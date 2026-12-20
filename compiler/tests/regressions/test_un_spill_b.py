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

    def test_reverse(self):
        self.check(b'                  Article 4\n                       1. This Convention shall apply\n', b'Article 4')

    def test_forward(self):
        self.check(b'1. The Parties shall                 Article 10\nact in good faith.                   1. Every State shall\n', b'Article 10')

    def test_close(self):
        self.check(b'                   Article 15             IN WITNESS WREREOF the undersigned Pleni-\n', b'IN WITNESS')

    def test_chapter(self):
        self.check(b'\nEach State shall notify the others.\n\n                  CHAPITRE VI.           DtFINITIONS\n', b'CHAPITRE')

    def test_rules(self):
        self.check(b'\nREGLAMENTO\n\nINDICE\nRegla 1. Registro\nRegla 2. Solicitud\n\nRegla 1\nRegistro\nEl registro sera publico.\n\nRegla 2\nSolicitud\nToda solicitud sera escrita.\n', b'El registro')

    def test_first(self):
        # OCR drops one I in the second heading, not evidence against the first.
        data = (b'Accord\n\nArticle premier\nChaque Partie contractante accorde les droits suivants.\n\n'
                b'Article I\nLes services seront exploites.\n\nArticle III\nAfin de prevenir les retards.\n\n'
                b'Article IV\nChaque Partie communique les renseignements.\n')
        rows = list(adapter.plan(data, [(1, 0, len(data))]))
        pos = data.index(b'Chaque Partie')
        k, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
        self.assertTrue(k == 'unparsed' or (k == 'provision' and info[1] == 1), rows)

    def test_control(self):
        data = b''.join(f'Article {i}\n\nSee Article 9 and CHAPITRE VI.\n\n'.encode()
                        for i in range(1, 11))
        rows = list(adapter.plan(data, [(1, 0, len(data))]))
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                         list(range(1, 11)))
