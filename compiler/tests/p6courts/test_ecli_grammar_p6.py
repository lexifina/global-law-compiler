"""ECLI court codes are 1 to 7 letters or digits in mixed case (FLAG-30128): BVerwG, BVerfG, BFH."""
import unittest

from compiler.frontends.p6courts import adapter, run


def de_ids(ecli, text):
    rec = run.record("de-bverwg", dict(decision_id="fixture", file="fixture.txt", case_number="",
                                       official_identifier=ecli, source="Fobbe"))
    out = {}
    adapter.emit(out, run.idkeys, "sample", rec, text.encode())
    return out["decision"][0]["official_ids"]


class EcliGrammarP6(unittest.TestCase):
    def test_mixed_case_court_codes(self):
        for v in ("ECLI:DE:BVerwG:1997:260297U6C3.96.0", "ECLI:DE:BVerfG:2020:rs20200505.2bvr085915",
                  "ECLI:DE:BFH:2019:U.150519.IR3018.0", "ECLI:NL:HR:2009:BI1248", "ECLI:FR:CCASS:2019:C300012"):
            self.assertTrue(adapter.ECLI_RX.fullmatch(v), v)

    def test_bad_forms_rejected(self):
        for v in ("ECLI:de:BVerwG:1997:X1", "ECLI:DE:BVerwGXYZ:1997:X1", "ECLI:DE:9BVerwG:1997:X1",
                  "ECLI:DE:B.VerwG:1997:X1", "ECLI:DE:BVerwG:97:X1", "ECLI:DE::1997:X1"):
            self.assertIsNone(adapter.ECLI_RX.fullmatch(v), v)

    def test_lone_cite_mixed_case(self):
        self.assertTrue(adapter._LONE_CITE.fullmatch("1) ECLI:DE:BVerwG:2021:120321U3C1.20.0."))

    def test_de_header_ecli_stated(self):
        v = "ECLI:DE:BVerwG:1997:260297U6C3.96.0"
        t = "BUNDESVERWALTUNGSGERICHT\n\n" + v + "\n\nIM NAMEN DES VOLKES\n\nURTEIL\n\nBVerwG 6 C 3.96\n\nGr\u00fcnde:\n\nDie Revision ist unbegr\u00fcndet.\n"
        self.assertIn(["official_id", v], de_ids(v, t))  # scheme ecli waits for the harness (FLAG-30128)

    def test_de_ecli_not_printed_not_stated(self):
        v = "ECLI:DE:BVerwG:1997:260297U6C3.96.0"
        t = "BUNDESVERWALTUNGSGERICHT\n\nIM NAMEN DES VOLKES\n\nURTEIL\n\nGr\u00fcnde:\n\nDie Revision ist unbegr\u00fcndet.\n"
        self.assertFalse([x for x in de_ids(v, t) if x[1] == v])


if __name__ == "__main__":
    unittest.main()


class EcliSchemeP6(unittest.TestCase):
    def test_scheme_split(self):
        self.assertTrue(adapter.ECLI_SCHEME.fullmatch("ECLI:NL:HR:2009:BI1248"))
        self.assertIsNone(adapter.ECLI_SCHEME.fullmatch("ECLI:DE:BVerwG:1997:260297U6C3.96.0"))
