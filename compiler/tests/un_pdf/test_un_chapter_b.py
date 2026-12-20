"""FLAG-20228: a provision cannot silently own competing display heads."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Chapter(unittest.TestCase):
    def parse(self, chapter=False):
        text = b''
        for i in range(1, 11):
            if chapter and i == 6:
                text += b'CAPiTULO VI. ORGANIZAC1ON INSTITUCIONAL\n\n'
            text += (f'Article {i}\n\nEach State shall act in accordance with '
                     'Article 2 and Article 5 of this agreement.\n\n').encode()
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        return text, rows

    def test_chapter(self):
        text, rows = self.parse(chapter=True)
        pos = text.index(b'CAPiTULO')
        self.assertFalse(any(k == 'provision' and a <= pos < b
                             for k, a, b, _, _ in rows))

    def test_inline(self):
        _, rows = self.parse()
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                         list(range(1, 11)))

    def test_uppercase_title_only(self):
        for word in ("CAPiTULO", "CAPíTULO"):
            self.assertTrue(adapter.DIVHEAD.match(word + " VI. ORGANIZAC1ON"))
            self.assertFalse(adapter.DIVHEAD.match(word + " VI de este Tratado"))
            self.assertFalse(adapter.DIVHEAD.match(word + " GENERAL"))
