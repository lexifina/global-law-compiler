"""FLAG-20227: a provision cannot silently own competing display heads."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Display(unittest.TestCase):
    def parse(self, columns=False):
        text = b''
        for i in range(1, 11):
            text += (f'Article {i}\n\nEach State shall act in accordance with '
                     'Article 2 and Article 5 of this agreement.\n\n').encode()
            if columns and i == 4:
                text += (b'             Article 2                          Subject to its right\n'
                         b'The coastal State has the right                 Article 5\n'
                         b'to take appropriate measures.                  Article 6\n\n')
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        return text, rows

    def test_columns(self):
        text, rows = self.parse(columns=True)
        for n in (2, 5, 6):
            with self.subTest(n=n):
                pos = text.index(f'    Article {n}'.encode()) + 4
                kind, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
                self.assertTrue(kind == 'unparsed' or
                                (kind == 'provision' and info[1] == n))

    def test_inline(self):
        _, rows = self.parse()
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                         list(range(1, 11)))

    def test_band_bounds(self):
        text, rows = self.parse(columns=True)
        self.assertEqual([(s, e, info) for k, s, e, info, _ in rows if k == "unparsed"],
                         [(text.index(b"Article 4\n"), text.index(b"Article 5\n\n"), "column_interleave")])
        self.assertEqual(b"".join(text[s:e] for _, s, e, _, _ in rows), text)

    def test_one_sided_or_inline(self):
        text, _ = self.parse(columns=True)
        for old, new in [(b"Article 2  ", b"Article 7  "),
                         (b"Article 6\n\n", b"Article 6 applies.\n\n"),
                         (b"Article 5\n", b"Article 8\n")]:
            variant = text.replace(old, new, 1)
            self.assertNotEqual(variant, text)
            rows = adapter.plan(variant, [(1, 0, len(variant))])
            self.assertEqual([i[1] for k, _, _, i, _ in rows if k == "provision"],
                             list(range(1, 11)))
