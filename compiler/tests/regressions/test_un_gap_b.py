"""A skipped-number count does not mark the missing body bytes."""
import unittest
from importlib.util import find_spec

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Gap(unittest.TestCase):
    def owner(self, label, body):
        text = ''.join(f'Article {label if i == 8 else i} {body}\n\n'
                       for i in range(1, 11)).encode()
        start = text.index(f'Article {label} '.encode())
        end = text.index(b'Article 9')
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        for kind, lo, hi, info, _ in rows:
            if lo <= start < hi:
                self.assertGreaterEqual(hi, end - 2)
                return (kind, info[1] if kind == 'provision' else None)
        self.fail('no owner')

    def test_corroborated_gap(self):
        for body in ('OBJET\nLes parties conviennent de ce qui suit.',
                     'Measures shall be taken to promote development.'):
            with self.subTest(body=body):
                self.assertIn(self.owner('&', body),
                              [('provision', 8), ('unparsed', None)])

    def test_clean(self):
        self.assertEqual(self.owner('8', 'The parties shall notify each other.'),
                         ('provision', 8))

    def test_no_gap(self):
        body = 'The parties shall notify each other.\nArticle & Annex references follow.'
        self.assertEqual(self.owner('8', body), ('provision', 8))
