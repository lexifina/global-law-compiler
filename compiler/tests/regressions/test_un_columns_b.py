"""FLAG-20227/8: a provision cannot silently own competing display heads."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Display(unittest.TestCase):
    def parse(self, columns=False, chapter=False, dot=False):
        text = b''
        for i in range(1, 11):
            if dot and i == 5:
                text += (b"security services.               Article.5\n"
                         b"      (a) From the coming into force of this agreement, "
                         b"each State shall give effect to Article.5.1 herein.\n\n")
                continue
            if chapter and i == 6:
                text += b'CAPiTULO VI. ORGANIZAC1ON INSTITUCIONAL\n\n'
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

    def test_chapter(self):
        text, rows = self.parse(chapter=True)
        pos = text.index(b'CAPiTULO')
        self.assertFalse(any(k == 'provision' and a <= pos < b
                             for k, a, b, _, _ in rows))

    def test_inline(self):
        _, rows = self.parse()
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                         list(range(1, 11)))

    def test_dot(self):
        """FLAG-20230: right-edge heading, unlike a dotted citation."""
        text, rows = self.parse(dot=True)
        pos = text.index(b'Article.5\n')
        k, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
        self.assertFalse(any(k == 'provision' and a == text.index(b'Article.5.1')
                             for k, a, _, _, _ in rows))
        self.assertTrue(k == 'unparsed' or (k == 'provision' and info[1] == 5))
