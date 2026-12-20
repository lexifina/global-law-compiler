import unittest

from .coverage import ownership_errors


class Separators(unittest.TestCase):
    def check(self, gap, **kwargs):
        owners = [('t', 0, 1, 'p'), ('t', len(gap)+1, len(gap)+2, 'q')]
        return ownership_errors({'t': b'a'+gap+b'b'}, owners, [], **kwargs)

    def test_complete_strict_set(self):
        points = [*range(9, 14), 32, 133, 160, 5760, *range(8192, 8203),
                  8232, 8233, 8239, 8287, 12288]
        data = ''.join(map(chr, points)).encode()
        evidence = []
        self.assertFalse(self.check(data, gaps=evidence))
        self.assertEqual(evidence, [('t', 1, len(data)+1, tuple(points), True)])

    def test_non_separators(self):
        for ch in ('\x1c', '\x1f', '\u200b', '\ufeff', '.', 'a', '\u0300', '\u180e'):
            self.assertTrue(self.check((' '+ch+'\u2006').encode()), repr(ch))
        self.assertTrue(self.check(b' \x1c\n'))

    def test_bad_encoding(self):
        for b in (b'\xa0', b'\xe2\x80', b'\xc0\xa0', b'\xff'):
            self.assertTrue(self.check(b))
        self.assertTrue(self.check(b' ', encoding='unknown'))

    def test_cut_or_substantive_byte(self):
        data = {'t': 'a\u2006xb'.encode()}
        good = [('t', 0, 1, 'one'), ('t', 4, 6, 'two')]
        self.assertFalse(ownership_errors(data, good, []))
        for start in (2, 3, 5):
            self.assertTrue(ownership_errors(data, [good[0], ('t', start, 6, 'two')], []))

    def test_not_blank_document(self):
        self.assertTrue(ownership_errors({'t': b'  \n'}, [], []))
