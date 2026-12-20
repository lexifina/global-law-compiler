"""Printed legislative targets inside decisions. No implied resolution."""
import unittest
from tlg_expected import known

from compiler.frontends.courts.families import fam_br, fam_pt, jx


class LusophoneExtent(unittest.TestCase):
    def check(self, family, target, rest, exact=False):
        prefix = "§ ٣ « "
        text = prefix + target + rest
        spans = [c for c in jx.extract(text, family.FAM)["citations"]
                 if c["type"] == "leg" and c["start"] == len(prefix)]
        self.assertEqual(1, len(spans))
        c, = spans
        self.assertEqual(c["raw"], text[c["start"]:c["end"]])
        if exact:
            self.assertEqual(target, c["raw"])
        else:
            self.assertTrue(c["raw"].startswith(target), (target, c["raw"]))

    @known("FLAG-40229")
    def test_implicit_inciso(self):
        for number, part, source in [("932", "III", "do CPC"), ("243", "I", "do CPP"),
                                     ("5º", "XI", "da Constituição")]:
            with self.subTest(number=number):
                self.check(fam_br, f"art. {number}, {part}", ", " + source + ".")

    @known("FLAG-40230")
    def test_letter(self):
        for token, tail in [("791- A", " da CLT."), ("896-\nA", ", caput, da CLT."),
                            ("791 – A", " §4.º da CLT."), ("235-\nC", " da CLT.")]:
            with self.subTest(token=token):
                self.check(fam_br, "art. " + token, tail)

    @known("FLAG-40232")
    def test_series(self):
        for family in (fam_pt, fam_br):
            for series in ("666 e 677", "45 e 46", "105 e 106", "8 e 28", "1 e 2", "41 e 43"):
                with self.subTest(family=family.FAM["name"], series=series):
                    self.check(family, "artigos " + series, " do presente Diploma.")

    @known("FLAG-40231")
    def test_no_stranded_connector(self):
        for text, fragment in [("art. 170, caput e IV, da CF.", " e"),
                               ("art. 175, caput da\nC.F.", " da"),
                               ("artigo 896,\ncaput e parágrafos, da CLT.", " e")]:
            with self.subTest(text=text):
                cites = jx.extract(text, fam_br.FAM)["citations"]
                first, = [c for c in cites if c["start"] == 0 and c["type"] == "leg"]
                self.assertIn("caput", first["raw"])
                self.assertFalse(first["raw"].rstrip().endswith(fragment), first["raw"])

    def test_controls(self):
        self.check(fam_pt, "artigo 4.º", " e 2 do artigo 5.º", exact=True)
        self.check(fam_pt, "artigos 45.º e 46.º", " do CPC.")
        self.check(fam_br, "art. 791-A", " da CLT.")
        self.check(fam_br, "art. 932", ", III capítulo.", exact=True)
        self.check(fam_br, "art. 791", " – A lei diz", exact=True)
        self.check(fam_br, "art. 932, inciso III", ", do CPC.")
