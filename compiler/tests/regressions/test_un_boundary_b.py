"""A page header and an upcoming title are not part of the previous article."""
import unittest
from importlib.util import find_spec


@unittest.skipUnless(find_spec('compiler.frontends.un_pdf'), 'requires UN profile')
class Boundary(unittest.TestCase):
    def check_boundary(self, title, page):
        from compiler.frontends.un_pdf import adapter
        def block(i):
            return f'Article {i}\nEach State shall keep records.\n\n'.encode()
        left = b''.join(map(block, range(1, 7)))
        right = title + b'\n\n' + b''.join(map(block, range(7, 12)))
        text = left + right
        pages = [(1, 0, len(left)), (2, len(left), len(text))] if page else [(1, 0, len(text))]
        rows = list(adapter.plan(text, pages))
        if hasattr(adapter, "_running"):
            rows = list(adapter._without_running(text, rows, adapter._running(text, pages)))
        if hasattr(adapter, "_before_label"):
            rows = list(adapter._before_label(text, rows))
        self.assertEqual(b''.join(text[s:e] for _, s, e, *_ in rows), text)
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'], list(range(1, 12)))
        pos = text.index(title.strip())
        self.assertFalse(any(k == 'provision' and s <= pos < e and i[1] == 6
                             for k, s, e, i, _ in rows))

    def test_running(self):  # FLAG-10312
        self.check_boundary(b'112            United Nations - Treaty Series              1951', True)

    def test_new_title(self):  # FLAG-10313
        self.check_boundary(b'                  TITLE III', False)

    def test_new_heading(self):
        self.check_boundary(b' SURVEILLANCE DES MARCHANDISES ET DES MOYENS DE TRANSPORT', False)

    def test_title_after_counting_folios_and_volume(self):
        from compiler.frontends.un_pdf import adapter

        def block(i):
            return b' ' * 12 + f'Article {i}\nEach State shall keep records.\n\n'.encode()

        body = b''
        pages = []
        for i in range(3):
            start = len(body)
            body += block(2*i+1) + block(2*i+2) + b' ' * 47 + f'{341+i}\n'.encode()
            pages.append((i+1, start, len(body)))
        start = len(body)
        body += b' ' * 39 + 'Volume 3206, I‑54742\n\n\n'.encode()
        body += b' ' * 15 + b'SURVEILLANCE DES MARCHANDISES ET DES MOYENS DE TRANSPORT\n'
        body += b''.join(map(block, range(7, 12)))
        pages.append((4, start, len(body)))
        rows = list(adapter.plan(body, pages))
        self.assertEqual(b''.join(body[s:e] for _, s, e, *_ in rows), body)
        for token, expected in ((b'343', 'running'), (b'Volume', 'running'),
                                (b'SURVEILLANCE', 'heading'), (b'Article 7', 'provision')):
            self.assertEqual([kind for kind, s, e, *_ in rows if s <= body.index(token) < e],
                             [expected], token)
