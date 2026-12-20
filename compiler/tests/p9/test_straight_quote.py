"""A quotation opened by a straight mark at the end of an amending formula ('ce qui suit : "')."""
import unittest
from compiler.frontends.multilang import labels


class StraightQuote(unittest.TestCase):
    def rows(self, text, lang="fr"):
        return [(r["key"], r["scope"], r["suffix"]) for r in labels.segment(text, lang)]

    def test_open_close(self):
        for lang, verb in [("fr", "remplacé par ce qui suit :"), ("nl", "vervangen als volgt :"),
                           ("de", "wie folgt ersetzt:"), ("nl", "luidt :")]:
            with self.subTest(lang=lang, verb=verb):
                text = (f"Art. 1. Le texte est {verb} \"\nArt. 2. § 1er. Nouveau texte.\n"
                        f"Art. 3. Suite du texte.\".\nArt. 2. Disposition finale.")
                q = ["art:1", "quote:_1"]
                self.assertEqual(self.rows(text, lang),
                                 [("1", [], 0), ("2", q, 0), ("3", q, 0), ("2", [], 0)])

    def test_plain_quote_inline_not_opened(self):
        text = "Art. 1. Le mot \"x\" est remplacé.\nArt. 2. Suite.\nArt. 3. Fin."
        self.assertEqual(self.rows(text), [("1", [], 0), ("2", [], 0), ("3", [], 0)])


if __name__ == "__main__":
    unittest.main()
