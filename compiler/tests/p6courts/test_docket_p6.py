"""FLAG-60127: dockets in official_ids only where the held copy states them (P6 courts)."""
import unittest

from compiler.frontends.p6courts import run
from compiler.frontends.p6courts import adapter


def ids_of(court, number, text):
    rec = run.record(court, dict(decision_id="fixture", file="fixture.txt", case_number=number, source="Fobbe"))
    out = {}
    run.adapter.emit(out, run.idkeys, "sample", rec, text.encode())
    return out["decision"][0]["official_ids"]


class DocketP6(unittest.TestCase):
    def test_fr_dotted_print(self):
        # the catalogue lists 94-11108; the decision prints "94-11.108": the printed form is kept
        ids = ids_of("fr-cass", "94-11108; 94-13015", "Joint les pourvois n°s 94-11.108 et 94-13.015, qui sont connexes ;\n\nAttendu que")
        self.assertEqual(ids, [["docket", "94-11.108"], ["docket", "94-13.015"]])

    def test_pl_caption_line_in_body_not_taken(self):
        # the number opens the reasons, outside the identity region: the K05 check accepts ids only
        # in the identity region, so the adapter does not state it (B1.4 regression, 26 PL trees held)
        t = "Wyrok\n\nNaczelny Sąd Administracyjny oddala skargę kasacyjną.\n\nUZASADNIENIE\n\nII OSK 1465/12\n\nUzasadnienie\n\nSąd zważył."
        self.assertEqual([x for x in ids_of("pl-nsa", "II OSK 1465/12", t) if x[0] == "docket"], [])

    def test_pl_caption_line_in_head(self):
        t = "Sygn. akt II OSK 1465/12\n\nWyrok\n\nNaczelny Sąd Administracyjny oddala skargę kasacyjną.\n\nUZASADNIENIE\n\nSąd zważył."
        self.assertIn(["docket", "II OSK 1465/12"], ids_of("pl-nsa", "II OSK 1465/12", t))

    def test_pl_running_text_not_taken(self):
        t = ("Wyrok\n\nNaczelny Sąd Administracyjny oddala skargę kasacyjną.\n\nUZASADNIENIE\n\n"
             "Sprawy o sygn. akt: II GSK 2175/14 i II GSK 2176/14 połączono do wspólnego rozpoznania.\n")
        self.assertEqual([x for x in ids_of("pl-nsa", "II GSK 2175/14", t) if x[0] == "docket"], [])

    def test_other_number_never_taken(self):
        # the number of the decision under appeal is printed in the head, the catalogue number nowhere
        t = "BUNDESVERWALTUNGSGERICHT\n\nBESCHLUSS\n\nVGH 19 B 01.1234\n\nIn der Verwaltungsstreitsache"
        self.assertEqual(ids_of("de-bverwg", "1 B 70.02", t), [])

    def test_no_partial_token(self):
        self.assertEqual(adapter._printed("II OSK 1465/12", [b"II OSK 1465/123 und"]), None)
        self.assertEqual(adapter._printed("6 C 3.96", [b"BVerwG 16 C 3.96"]), None)

    def test_nl_markup(self):
        src = b'<open-rechtspraak><rdf:RDF><psi:zaaknummer rdfs:label="Zaaknr">15/04946, 15/04947</psi:zaaknummer>'
        self.assertEqual(adapter._nl_markup_dockets(src), ["15/04946", "15/04947"])
        self.assertEqual(adapter._dockets({"case_number": "15/04946, 15/04947"}), ["15/04946", "15/04947"])


if __name__ == "__main__":
    unittest.main()
