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

    def test_only_unique_eight(self):
        for n, extra in [(5, ''), (8, 'Article & Deuxième possibilité.\n')]:
            text = ''.join(('Article & Corps.\n' + extra if i == n else
                            f'Article {i} Texte en vigueur.\n') for i in range(1, 11)).encode()
            rows = adapter.plan(text, [(1, 0, len(text))])
            self.assertFalse(any(k == 'provision' and info[1] == n for k, _, _, info, _ in rows))

    def test_keep_printed_label(self):
        text = ''.join(f'Article {i if i != 8 else "&"} Texte en vigueur.\n'
                       for i in range(1, 11)).encode()
        rows = adapter.plan(text, [(1, 0, len(text))])
        self.assertEqual([(lo, info[0], info[4], info[5]) for k, lo, _, info, _ in rows
                          if k == 'provision' and info[1] in (8, 9)],
                         [(text.index(b'Article &'), 'Article &', True, 0),
                          (text.index(b'Article 9'), 'Article 9', False, 0)])

    def test_first_paragraph_before_gap(self):
        # Single-space first paragraphs in the same stream must not hide 7.
        for para in ('1. Les Etats parties', '1. The parties'):
            text = ''.join(f'Article {"&" if i == 8 else i} {para} ...\n'
                           if i in (6, 7, 8) else f'Article {i}. Texte.\n'
                           for i in range(1, 11)).encode()
            rows = adapter.plan(text, [(1, 0, len(text))])
            self.assertEqual([info[1] for k, _, _, info, _ in rows if k == 'provision'],
                             list(range(1, 11)))
        for tail in ('1. of this Agreement', '1.4 applies', '2. Another paragraph'):
            self.assertIsNone(adapter.FIRST_PARA.match('Article 6 ' + tail))
