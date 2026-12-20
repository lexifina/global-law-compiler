"""FLAG-20310: a compact table of contents printed before the articles is an index, not a run of
articles; the printed article count reads each article heading of the body once."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter

BODY = 'The Parties shall act in accordance with the provisions of this Agreement and inform each other.'


def doc(title, n=5):
    toc = ''.join(f'Article {i}: Section {i}\n' for i in range(1, n + 1))
    body = ''.join(f'Article {i}\n\n{BODY}\n\n' for i in range(1, n + 1))
    return f'{title}\n{toc}\n{body}'.encode()


class ContentsCount(unittest.TestCase):
    def test_contents_not_counted(self):
        for title in ('TABLE OF CONTENTS', 'Table des matières', 'CONTENTS'):
            with self.subTest(title=title):
                A = doc(title)
                n, basis = adapter.printed_sequence(A)
                self.assertEqual(n, 5, basis)

    def test_parallel_body_still_counted(self):
        body = ''.join(f'Article {i}\n\n{BODY}\n\n' for i in range(1, 6))
        n, _ = adapter.printed_sequence((body + body).encode())
        self.assertEqual(n, 10)


if __name__ == '__main__':
    unittest.main()
