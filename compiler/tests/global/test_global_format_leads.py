"""Screen physical line prefixes without changing expression bytes or offsets."""
import unittest

from test_global_quote_extent import CASES, MARKERS, absorb, known, screen


LEADS = '\u200b\ufeff\u2060\u061c\u2067\u202b'
CONTROLS = '\u200e\u200f\u200c\u00a0'


def decorated(marker, char):
    kind, line, cls = marker
    close = {'\u2067': '\u2069', '\u202b': '\u202c'}.get(char, '')
    return kind, char + line + close, cls


@unittest.skipUnless(absorb, 'requires shared absorption screen')
class FormatLead(unittest.TestCase):
    def exercise(self, leads):
        for name, text in CASES.items():
            for marker in MARKERS:
                for char in leads:
                    for scope, level in [('plain', 'high'), ('inside', 'low')]:
                        with self.subTest(name=name, line=marker[1], char=ord(char), scope=scope):
                            result = screen(text, scope, decorated(marker, char))
                            self.assertEqual(result, [(marker[2], level)])

    def test_controls(self):
        self.exercise(CONTROLS)

    def test_not_inside_word(self):
        for char in LEADS:
            for marker in MARKERS:
                kind, line, cls = marker
                broken = kind, line[:2] + char + line[2:], cls
                self.assertEqual(screen('Article 2', 'plain', broken), [])

    @known('FLAG-40266')
    def test_leading_format(self):
        self.exercise(LEADS)

    def arabic(self, wrapper):
        for label in ('الفصل الثاني', 'الفصل الرابع', 'الفصل الخامس', 'صدر في مدينة'):
            with self.subTest(label=label):
                line = '\u202b' + label + '\u202c' if wrapper else label
                expected = 'signature' if label.startswith('صدر') else 'division'
                self.assertEqual((absorb.match_line(line) or (None,))[0], expected)

    def test_arabic_control(self):
        self.arabic(False)

    @known('FLAG-40266')
    def test_arabic_rle(self):
        self.arabic(True)
