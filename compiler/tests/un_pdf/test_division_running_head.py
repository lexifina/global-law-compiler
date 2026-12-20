"""Absorb class (provision/division): a division line printed right after a running head or folio
("Volume 2204, 1-39130", a page number) or with an OCR separator ("CHAPITRE 1er. -", "CHAPITRE 3.-AssURANCE")
or in German, Dutch or Italian ("Abschnitt 3", "HOOFDSTUK II", "Capo I") is a heading of its own and
does not stay in the article before it."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter

BODY = ('The Parties shall act in accordance with the provisions of '
        'this Agreement and shall inform each other.')
CASES = [(b'', b'CHAPITRE 1er. -'), (b'', b'TITRE III. -'), (b'', b'Abschnitt 3'),
         (b'', b'HOOFDSTUK II'), (b'', b'Capo I'),
         (b'Volume 2204, 1-39130', b'CHAPITRE II'),
         (b'17', b'CHAPTER III')]


def doc(head, div):
    text = b''
    for i in range(1, 9):
        if i == 5:
            text += (head + b'\n' if head else b'') + div + b'\n\n'
        text += f'Article {i}\n\n{BODY}\n\n'.encode()
    return text


class DivisionAfterRunningHead(unittest.TestCase):
    def test_division_cut(self):
        for head, div in CASES:
            with self.subTest(div=div):
                text = doc(head, div)
                rows = list(adapter.plan(text, [(1, 0, len(text))]))
                pos = text.index(div)
                self.assertFalse(any(k == 'provision' and a <= pos < b for k, a, b, _, _ in rows))
                self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'], list(range(1, 9)))

    def test_sentence_stays(self):
        text = doc(b'', b'Abschnitt 3 dieses Abkommens gilt entsprechend.')
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        pos = text.index(b'Abschnitt 3')
        self.assertTrue(any(k == 'provision' and a <= pos < b for k, a, b, _, _ in rows))


if __name__ == '__main__':
    unittest.main()
