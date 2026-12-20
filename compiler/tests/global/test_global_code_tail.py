"""A code title cannot absorb the start of a distinct statutory address."""
import unittest
from tlg_expected import known
from test_global_printed_id import frontend


class Successor(unittest.TestCase):
    def scans(self, pilot):
        if pilot:
            p = frontend("p6courts.cites")
            return lambda t: [(i, j) for i, j, _, role, _ in p.find("fr-cass", t)
                              if role == "legislation"]
        jx = frontend("courts.families.jx")
        fr = frontend("courts.families.fam_fr")
        return lambda t: [(x["start"], x["end"])
                          for x in jx.citations(t, fr.leg, fr.case)]

    @known("FLAG-40212")
    def test_boundary(self):
        for pilot in (False, True):
            scan = self.scans(pilot)
            for link in (" devenu l’", ", devenu l’", " ni celles des ", " et les "):
                with self.subTest(pilot=pilot, link=link):
                    first = "article L. 372-6 du code des communes"
                    second = ("article" if link.endswith("’") else "articles") + " L. 2224-11"
                    text = first + link + second + " du même code ;"
                    spans = scan(text)
                    self.assertTrue(any(i == len(first+link) and j >= i+len(second)
                                        for i, j in spans), spans)
                    self.assertTrue(any(i == 0 and 16 <= j <= len(first) for i, j in spans))

    @known("FLAG-40214")
    def test_transfer(self):
        for pilot in (False, True):
            scan = self.scans(pilot)
            for token in ("article P.3.3.2", "article L . 112-3", "article L. 112-3",
                          "articles 3sexies et 3septies"):
                with self.subTest(pilot=pilot, token=token):
                    self.assertEqual(scan(token), [(0, len(token))])
