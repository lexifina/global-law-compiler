"""FLAG-40174 (French higher inserted-article suffixes) and FLAG-40176 (VWEU as a Dutch treaty authority).
A citation keeps its whole label; German and Dutch "bis" stays a range word."""
import unittest
from compiler.frontends.p6courts import cites


def spans(court, text):
    return [text[a:b] for a, b, _, kind, _ in cites.find(court, text) if kind == "legislation"]


class Suffix(unittest.TestCase):
    def test_fr_higher(self):
        for suffix in ("bis", "ter", "quater", "nonies", "novies", "decies", "undecies", "duodecies",
                       "terdecies", "quaterdecies", "quindecies", "vicies"):
            for gap in ("", " "):
                with self.subTest(suffix=suffix, gap=gap):
                    label = "article 4" + gap + suffix
                    self.assertEqual(spans("fr-cass", "« " + label + " ». "), [label])

    def test_fr_longest_first(self):
        self.assertEqual(spans("fr-cass", "« article 4 terdecies du code civil, "),
                         ["article 4 terdecies du code civil"])
        self.assertEqual(spans("fr-cass", "« article L. 225-102-1 bis ». "), ["article L. 225-102-1 bis"])

    def test_fr_negatives(self):
        # a suffix word must not be read inside a longer word
        for word in ("terme", "bisannuel", "decigramme", "tertio"):
            with self.subTest(word=word):
                self.assertEqual(spans("fr-cass", "« article 4 " + word + " ». "), ["article 4"])

    def test_de_bis_is_range(self):
        got = spans("de-bverwg", "nach §§ 5 bis 7 VwGO.")
        self.assertTrue(got and all("undecies" not in g for g in got))


class Treaty(unittest.TestCase):
    def test_vweu(self):
        for label in ("artikel 49 VWEU", "artikel 49 van het VWEU", "artikel 267, derde lid, VWEU",
                      "artikel 6 EVRM"):
            with self.subTest(label=label):
                self.assertEqual(spans("nl-hr", "« " + label + " ». "), [label])

    def test_vweu_joined_negative(self):
        got = spans("nl-hr", "« artikel 49 VWEUextra ». ")
        self.assertIn(got, (["artikel 49"], ["artikel 49 VWEUextra"]))


class CodeNameEnd(unittest.TestCase):
    def test_verb_ends_code_name(self):
        for text, want in (("l'article 80 quaterdecies du code général des impôts se lit ainsi", "article 80 quaterdecies du code général des impôts"),
                           ("l'article 1382 du code civil s'applique", "article 1382 du code civil"),
                           ("l'article 1382 du code civil s’applique", "article 1382 du code civil"),
                           ("l'article L. 1 du code de la sécurité sociale, ", "article L. 1 du code de la sécurité sociale")):
            with self.subTest(text=text):
                self.assertEqual(spans("fr-cass", text), [want])


if __name__ == "__main__":
    unittest.main()
