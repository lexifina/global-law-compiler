"""FLAG-20234: corroborated display heads in flattened columns."""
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

    def test_control(self):
        data = b''.join(f'Article {i}\n\nSee Article 9 and CHAPITRE VI.\n\n'.encode()
                        for i in range(1, 11))
        rows = list(adapter.plan(data, [(1, 0, len(data))]))
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                         list(range(1, 11)))

    def test_display_requires_corroboration(self):
        for text in (b'                  Article 4\n                       2. Other\n',
                     b'See                 Article 10\n1. Each State\n',
                     b'See                 Article 10 applies\n                  1. Other\n',
                     b'                   Article 15             in particular\n'):
            with self.subTest(text=text):
                self.assertFalse(adapter._interleaved(text, 0, len(text), 6))

    def test_parallel_continuation(self):
        text = (b'Article 1\nEach State shall act.\nArticle 2\n'
                b'Left text                      Article 5\n'
                b'continues here.                1. Each State shall act.\n'
                b'                  Article 3                       and shall\n'
                b'The Parties agree                 2. Each State shall comply.\n'
                b'Article 4\nFinal text.\n')
        for marker in (b'2.', b'also'):
            data = text.replace(b'2.', marker)
            pos = data.index(marker + b' Each State')
            rows = adapter.plan(data, [(1, 0, len(data))])
            kind = next(k for k, s, e, *_ in rows if s <= pos < e)
            self.assertEqual(kind, 'unparsed' if marker == b'2.' else 'provision')
