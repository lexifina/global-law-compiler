"""fam_fr: a code title stops before a distinct address (FLAG-40212); printed prefixes P.3.3.2 and "L . 112-3"
are kept whole (FLAG-40214)."""
import unittest
from compiler.frontends.courts.families import jx, fam_fr as fr


def scan(t):
    return [(x["start"], x["end"]) for x in jx.citations(t, fr.leg, fr.case)]


class CodeTail(unittest.TestCase):
    def test_boundary(self):
        for link in (" devenu l’", ", devenu l’", " ni celles des ", " et les "):
            with self.subTest(link=link):
                first = "article L. 372-6 du code des communes"
                second = ("article" if link.endswith("’") else "articles") + " L. 2224-11"
                text = first + link + second + " du même code ;"
                spans = scan(text)
                self.assertTrue(any(i == len(first + link) and j >= i + len(second) for i, j in spans), spans)
                self.assertTrue(any(i == 0 and 16 <= j <= len(first) for i, j in spans), spans)

    def test_title_kept(self):
        t = "article L. 761-1 du code de justice administrative ;"
        (i, j), = scan(t)   # the title is read whole (the blank before ";" is part of the span, as before)
        self.assertEqual((i, t[:j].rstrip()), (0, t[:t.index(" ;")]))

    def test_transfer(self):
        for token in ("article P.3.3.2", "article L . 112-3", "article L. 112-3", "articles 3sexies et 3septies"):
            with self.subTest(token=token):
                self.assertEqual(scan(token), [(0, len(token))])

    def test_no_false_prefix(self):
        self.assertEqual(scan("article P. 3"), [])
