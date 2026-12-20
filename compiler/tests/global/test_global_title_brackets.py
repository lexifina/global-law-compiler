"""A cited title at offset zero is not evidence of a printed lead."""
import unittest

from test_global_adjacent_quotes import CASES, expected
from test_global_enacted_anchor import enacted_spans, read
from tlg_expected import known
from compiler.ids.keys import pexpr_key


TITLES = ('《》', '〈〉')
CONTROLS = ('「」', '『』', '«»', '„“', '„”', '“”', '‹›')


@unittest.skipIf(enacted_spans is None, 'needs shared enacted_spans provider')
class TitleObject(unittest.TestCase):
    def check_objects(self, pairs, supplied):
        for left, right in pairs:
            for frame, label in CASES.items():
                with self.subTest(pair=left+right, frame=frame):
                    body = left + label + right + ' is replaced.'
                    text = read(body, label if supplied else None)
                    self.assertEqual((text, pexpr_key(text)), expected(body))

    def test_counted(self):
        self.check_objects(TITLES + CONTROLS, False)

    @known('FLAG-40198')  # main before provider fix
    def test_quotations(self):
        self.check_objects(CONTROLS, True)

    @known('FLAG-40234')
    def test_titles(self):
        self.check_objects(TITLES, True)
