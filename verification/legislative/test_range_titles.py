"""Source-side ranges. Evidence for direct reading only, not a verdict."""
from unittest import TestCase
from range_titles import expand, before


class RangeTitles(TestCase):
    def test_multibyte_index(self):
        text = 'Předmluva\nČl. 1 Věc ... 5\n\nČl. 2-3 Místa……6\nČl. 4 Závěr ... 7\n'.encode()
        self.assertEqual(expand(text), [(1, 1, 11), (2, 3, text.index(b'2-')-5),
                                        (4, 4, text.index(b'4 Z')-5)])

    def test_malformed_ranges(self):
        for value in ['0', '3-2', '2-2', '2-', '1-a', '4.1', '4-6-7']:
            with self.subTest(value=value), self.assertRaises(ValueError):
                expand(('Čl. ' + value + ' Název').encode())

    def test_titles(self):
        for prefix in ['Působnost. ', 'Část.\r\n18\n\n']:
            title = 'SPRÁVA, PÉČE A ŽIVOTNÍ PROSTŘEDÍ'
            text = (prefix + title + '\n\nČLÁNEK 2').encode()
            a = len(prefix.encode())
            self.assertEqual(before(text, text.index('ČLÁ'.encode())), (a, a+len(title.encode())))

    def test_no_title_or_bad_anchor(self):
        self.assertIsNone(before('Péče.\nČLÁNEK 1'.encode(), 8))
        with self.assertRaises(ValueError):
            before(b'NO ANCHOR', 9)
        with self.assertRaises(UnicodeError):
            expand(b'\xff')
