"""A quoted commencement can have the next number in the outer instrument."""
import unittest
from tlg_expected import known
from test_global_quote_owner import CASES
from test_global_printed_id import frontend


SENTENCES = {
    'fr': 'Le présent arrêté entre en vigueur demain.',
    'nl': 'Dit besluit treedt morgen in werking.',
    'de': 'Dieser Erlass tritt morgen in Kraft.',
}


def commencement(labels, lang, token, close):
    end = ' »\nArt. 2. Y.' if close else ''
    text = f'Art. 1. X : « {token}.\nArt. 2. {SENTENCES[lang]}{end}'
    return [(r['key'], r['scope'], r['suffix']) for r in labels.segment(text, lang)]


def expected(close):
    host = ('2', [], 0)
    return [('1', [], 0)] + ([('2', ['art:1', 'quote:_1'], 0), host] if close else [host])


class FinalInside(unittest.TestCase):
    @known("FLAG-40181")
    def test_close(self):
        labels = frontend('multilang.labels')
        for lang in SENTENCES:
            for name, token in CASES.items():
                for close in (True, False):
                    with self.subTest(lang=lang, name=name, close=close):
                        self.assertEqual(commencement(labels, lang, token, close), expected(close))
