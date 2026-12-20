"""Insertion, quoted definitions and references must not renumber enacted text."""
import unittest
from test_global_quote_owner import CASES
from test_global_head_witness import available
if available:
    from compiler.frontends.multilang import labels


def rows(value, left='“', right='”'):
    return labels.segment(f'Art. 1. Insérer : «\nArt. 2. Le terme {left}{value}{right} est défini.\n'
                          'Art. 3. La suite. »\nArt. 3. Disposition finale.', 'fr')


@unittest.skipUnless(available, 'multilingual frontend not installed')
class Insert(unittest.TestCase):
    def check(self, value, left, right):
        result = rows(value, left, right)
        quote = ['art:1', 'quote:_1']
        self.assertIn(left + value + right, result[1]['text'])
        self.assertEqual([(r['key'], r['scope'], r['suffix']) for r in result],
                         [('1', [], 0), ('2', quote, 0), ('3', quote, 0), ('3', [], 0)])

    def test_plain(self):
        for name, value in CASES.items():
            with self.subTest(name=name):
                self.check(value, '', '')

    def test_nested(self):
        for name, value in CASES.items():
            with self.subTest(name=name):
                self.check(value, '“', '”')

    def test_citation_continuation(self):
        for lang, head, tail in [('fr', 'Art. 5', 'de la loi est remplacé.'),
                                 ('nl', 'Artikel V 51', 'van hetzelfde besluit vervalt.'),
                                 ('de', 'Artikel 5', 'des Gesetzes wird ersetzt.')]:
            for gap in (' ', '\t', '\u00a0', '\u202f', '\u2009'):
                with self.subTest(lang=lang, gap=gap):
                    line = head + gap + tail
                    result = labels.segment('Art. 1. Texte.\n' + line + '\nArt. 2. Fin.', lang)
                    self.assertEqual([r['key'] for r in result], ['1', '2'])
                    self.assertIn(line, result[0]['text'])
