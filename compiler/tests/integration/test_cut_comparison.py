"""Word loss and punctuation are not the same expression disagreement."""
import unittest

from compiler.ids.keys import pexpr_key

if __package__:
    from .cut_comparison import contrast
else:
    from cut_comparison import contrast


class LabelCuts(unittest.TestCase):
    def check(self, text, label, literal, shared, reason):
        # Offset in bytes rather than character positions; exclude neighboring words.
        src = ('前' + text + '後').encode()
        a, b, delta = contrast(src, 3, len(src) - 3, label)
        self.assertEqual((a, b), (pexpr_key(literal), pexpr_key(shared)))
        self.assertEqual(delta, reason)
        self.assertEqual(a == b, reason == 'same')

    def test_nonspaced_control(self):
        self.check('第三条本法', '第三条', '本法', '本法', 'same')
        self.check('## 題名\n（要旨）\n本法', None, '本法', '本法', 'same')

    def test_internal_mention(self):
        s = '（附則第2条第2項）\n第2条 期間'
        self.check(s, '第2条', '第2項）\n第2条 期間', s, 'embedded')
        self.check('Heading\nArt 5 text', 'Art 5', 'Heading\nArt 5 text',
                   'Heading\nArt 5 text', 'same')

    def test_partial_address(self):
        for s, start, remainder in [('§ 4 der Text', '§ 4 d', 'er Text'),
                                    ('Artículo 2I.-', 'Artículo 2', 'I.-'),
                                    ('Artículo 6.4.3.', 'Artículo 6', '4.3.')]:
            with self.subTest(start=start):
                self.check(s, start, remainder, s, 'continuation')

    def test_doubled_and_fullwidth(self):
        self.check('ART. I..- ley', 'ART. I', '- ley', '.- ley', 'separator')
        self.check('第五條：内容', '第五條', '：内容', '内容', 'separator')
        self.check('Artículo 11 .- T', 'Artículo 11', '- T', '.- T', 'separator')

    def test_decimal_punctuation(self):
        self.check('Art 3 .5% T', 'Art 3', '5% T', '.5% T', 'decimal-candidate')
        self.check('Art 3. 5% T', 'Art 3', '5% T', '5% T', 'same')

    def test_bad_extent(self):
        with self.assertRaises(ValueError):
            contrast(b'a', 0, 2, None)
