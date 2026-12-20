"""The elided article belongs to the body, not a dotted designation."""
import unittest
from test_global_head_witness import available
if available:
    from compiler.frontends.multilang import labels


@unittest.skipUnless(available, 'requires multilingual frontend')
class Elision(unittest.TestCase):
    def test_join(self):
        for apostrophe in ("'", '’'):
            for gap in (' ', ''):
                with self.subTest(apostrophe=apostrophe, gap=gap):
                    body = 'L' + apostrophe + 'article 6 est modifié.'
                    row = labels.heading('Article 1er.' + gap + body)
                    self.assertEqual((row['label_raw'], row['key'], row['rest']),
                                     ('Article 1er', '1', body))

    def test_dotted(self):
        self.assertEqual(labels.heading('Art. II.210. Texte')['key'], 'ii.210')
        self.assertEqual(labels.heading('Article 1er.L. Texte')['key'], '1.l')
