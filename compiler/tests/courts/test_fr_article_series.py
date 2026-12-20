"""FR family: plural article series keep every member (FLAG-40204)."""
import unittest
from compiler.frontends.courts.families import jx, fam_fr as fr

WHOLE = ["articles 105,109 et 110", "articles 881 , 885 et 891", "articles 15\n\nà 19",
         "articles11, 12 et 13", "articles174, 175 et 176", "articles38 et 39",
         "articles 535, 536, 537 et 538", "articles 691 à 704", "articles 14, 15,16, 17 et 18",
         "articles 2, 3, L. 10", "articles 2, 3 à R. 5", "articles 2, 3, 4 bis",
         "articles 25 à 28, 30,31, 34 à 36, 38 à 40"]
CUT = {"articles 14 et 15,1a déclaration": "articles 14 et 15", "article 5,2e alinéa": "article 5",
       "article 5,25 %": "article 5", "article 5,2024 euros": "article 5"}


def scan(t):
    return [t[x["start"]:x["end"]] for x in jx.citations(t, fr.leg, fr.case)]


class Series(unittest.TestCase):
    def test_whole(self):
        for tok in WHOLE:
            with self.subTest(tok=tok):
                self.assertEqual(scan("visés aux «" + tok + "»."), [tok])

    def test_cut(self):
        for tok, want in CUT.items():
            with self.subTest(tok=tok):
                self.assertEqual(scan(tok), [want])

    def test_glued_heading_not_read(self):
        for tok in ("Article3", "ARTICLE2"):
            with self.subTest(tok=tok):
                self.assertEqual(scan("\n" + tok + "\n"), [])



class EnDash(unittest.TestCase):
    """Singular "article" with an en dash is one compound number (FLAG-40195, LU 132–2); plural stays a range."""
    def test_singular(self):
        for tok in ("article 132–2", "article 132–2–1", "article 3–5 et 7"):
            with self.subTest(tok=tok):
                self.assertEqual(scan(tok), [tok])

    def test_plural_range_one_span(self):
        # FLAG-40207: a printed range is one span with both endpoints, never the first
        # endpoint alone (that would be an unconditional single reference)
        self.assertEqual(scan("articles 3–5"), ["articles 3–5"])
        self.assertEqual(scan("art. 3–5"), ["art. 3–5"])
        self.assertEqual(scan("Art. 16−21"), ["Art. 16−21"])
        self.assertEqual(scan("art.\n\n33–46"), ["art.\n\n33–46"])


if __name__ == "__main__":
    unittest.main()
