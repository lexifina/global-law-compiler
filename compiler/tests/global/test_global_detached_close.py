"""A balanced insertion does not become host material on wrapping its closer."""
import unittest
from tlg_expected import known
from test_global_quote_owner import CASES
from test_global_printed_id import frontend
from test_global_final_inside import SENTENCES, expected


class DetachedClose(unittest.TestCase):
    def check_lines(self, sentences):
        labels = frontend("multilang.labels")
        for lang, sentence in sentences.items():
            for name, token in CASES.items():
                for end in ("", " »\nArt. 2. Y.", "\n»\nArt. 2. Y."):
                    with self.subTest(lang=lang, frame=name, end=end):
                        text = f"Art. 1. X : « {token}.\nArt. 2. {sentence}{end}"
                        got = [(r["key"], r["scope"], r["suffix"])
                               for r in labels.segment(text, lang)]
                        self.assertEqual(got, expected(bool(end)))

    @known("FLAG-40211")
    def test_final(self):
        self.check_lines(SENTENCES)

    @known("FLAG-40211")
    def test_amend(self):
        self.check_lines({
            "fr": "Dans l\u0027article 19 du même arrêté, supprimer le mot X.",
            "nl": "In artikel 19 van hetzelfde besluit wordt X geschrapt.",
        })
