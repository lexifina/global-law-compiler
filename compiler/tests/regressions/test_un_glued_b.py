"""FLAG-20226: distinguish standalone glued ordinals from internal references."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Glued(unittest.TestCase):
    def stream(self, word, glue):
        text = b''
        starts = {}
        for i in range(1, 28):
            starts[i] = len(text)
            sep = '' if glue and i in (4, 20, 22, 26) else ' '
            text += (f'{word}{sep}{i}\n\nFirma del Tratado\n\n'
                     f'Todo Estado de conformidad con el {word} 20.1) '
                     'puede firmar el presente tratado.\n\n').encode()
        return starts, list(adapter.plan(text, [(1, 0, len(text))]))

    def test_gaps(self):
        for word in ('Articulo', 'Article', 'Artículo', 'Artikel'):
            starts, rows = self.stream(word, True)
            for i in (4, 20, 22, 26):
                with self.subTest(word=word, i=i):
                    kind, lo, hi, info, _ = next(r for r in rows
                                                if r[1] <= starts[i] < r[2])
                    self.assertTrue(kind == 'unparsed' or
                                    (kind == 'provision' and info[1] == i))
                    self.assertGreaterEqual(hi, starts[i + 1] - 2)

    def test_clean_and_inline(self):
        for word in ('Articulo', 'Article', 'Artículo', 'Artikel'):
            with self.subTest(word=word):
                starts, rows = self.stream(word, False)
                self.assertEqual([(info[1], lo) for kind, lo, _, info, _ in rows
                                  if kind == 'provision'], list(starts.items()))
