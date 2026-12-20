"""Moving a line break cannot erase an independently balanced quote."""
import unittest
from test_global_printed_id import frontend
from test_global_quote_owner import CASES


def layout(labels, lang, token, split):
    words = 'Les mots' if lang == 'fr' else 'De woorden'
    gap = '\n' if split else ' '
    text = (f'Art. 1. {token} : « {words} «{gap}X » :\n'
            'Art. 2. Y. »\nArt. 2. Z.')
    return [(r['key'], r['scope'], r['suffix']) for r in labels.segment(text, lang)]


EXPECTED = [('1', [], 0), ('2', ['art:1', 'quote:_1'], 0), ('2', [], 0)]


class NestedLayout(unittest.TestCase):
    def test_double_open(self):
        labels = frontend('multilang.labels')
        for name, token in CASES.items():
            for lang in ('fr', 'nl'):
                for split in (False, True):
                    with self.subTest(name=name, lang=lang, split=split):
                        self.assertEqual(layout(labels, lang, token, split), EXPECTED)
