"""FLAG-20230: a provision cannot silently own competing display heads."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Display(unittest.TestCase):
    def parse(self, dot=False):
        text = b''
        for i in range(1, 11):
            if dot and i == 5:
                text += (b"security services.               Article.5\n"
                         b"      (a) From the coming into force of this agreement, "
                         b"each State shall give effect to Article.5.1 herein.\n\n")
                continue
            text += (f'Article {i}\n\nEach State shall act in accordance with '
                     'Article 2 and Article 5 of this agreement.\n\n').encode()
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        return text, rows

    def test_dot(self):
        """FLAG-20230: right-edge heading, unlike a dotted citation."""
        text, rows = self.parse(dot=True)
        pos = text.index(b'Article.5\n')
        k, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
        self.assertFalse(any(k == 'provision' and a == text.index(b'Article.5.1')
                             for k, a, _, _, _ in rows))
        self.assertTrue(k == 'unparsed' or (k == 'provision' and info[1] == 5))

    def test_byte_start(self):
        text, _ = self.parse(dot=True)
        text = text.replace(b"security", "sécurité".encode())
        rows = adapter.plan(text, [(1, 0, len(text))])
        self.assertEqual([(s, i[0]) for k, s, e, i, _ in rows if k == "provision" and i[1] == 5],
                         [(text.index(b"Article.5\n"), "Article.5")])
        self.assertEqual([i[5] for k, _, _, i, _ in rows if k == "provision"], [0] * 10)

    def test_not_a_display_gap(self):
        text, _ = self.parse(dot=True)
        for old, new in [(b"Article.5\n", b"Article.5.1\n"),
                         (b"Article.5\n", b"Article.7\n"),
                         (b"(a) From", b"applies from"),
                         (b".               ", b". "),
                         (b"(a) From", b"(a) From.               Article.5\n(a) From")]:
            variant = text.replace(old, new)
            rows = adapter.plan(variant, [(1, 0, len(variant))])
            self.assertNotIn(5, [i[1] for k, _, _, i, _ in rows if k == "provision"])
