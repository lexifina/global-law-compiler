"""FLAG-60127: the catalogue's case numbers and official identifiers are carried on every decision row
(ext.catalogue, publisher metadata), while official_ids keeps only what the copy prints (K05)."""
import csv
import itertools
import os
import unittest

from compiler.frontends.p6courts import run

CORPORA = "/data/lint/jud/corpora"
COURTS = ("fr-cass", "nl-hr", "pl-nsa", "de-bverwg")   # coe-ecthr is sealed and never read


def emit(court, row, text):
    rec = run.record(court, dict(dict(decision_id="fixture", file="fixture.txt", source="Fobbe"), **row))
    out = {}
    run.adapter.emit(out, run.idkeys, "sample", rec, text.encode())
    return out["decision"][0]


PL_HEAD = ("SENTENCJA\n\nNaczelny Sąd Administracyjny w składzie: ... po rozpoznaniu skargi kasacyjnej "
           "od wyroku Wojewódzkiego Sądu Administracyjnego we Wrocławiu z dnia 1 lipca 2008 r. sygn. akt "
           "I SA/Wr 183/08 oddala skargę kasacyjną.\n\nUZASADNIENIE\n\nSąd zważył.")


class CatalogueIds(unittest.TestCase):
    def test_pl_catalogue_number_not_printed(self):
        d = emit("pl-nsa", dict(case_number="II FSK 1938/08", official_identifier="/doc/B4984CED3A"), PL_HEAD)
        self.assertEqual([x for x in d["official_ids"] if x[0] == "docket"], [])   # not printed: not stated
        cat = d["ext"]["catalogue"]
        self.assertEqual(cat["basis"], "publisher_metadata")
        self.assertEqual(cat["ids"], [["official_id", "/doc/B4984CED3A"], ["docket", "II FSK 1938/08"]])
        self.assertEqual(cat["row"], {"case_number": "II FSK 1938/08", "official_identifier": "/doc/B4984CED3A"})

    def test_lower_court_number_never_catalogue(self):
        d = emit("pl-nsa", dict(case_number="II FSK 1938/08"), PL_HEAD)
        self.assertNotIn("I SA/Wr 183/08", [v for _, v in d["ext"]["catalogue"]["ids"]])

    def test_de_mixed_case_ecli_and_docket(self):
        d = emit("de-bverwg", dict(case_number="6 C 3.96", official_identifier="ECLI:DE:BVerwG:1997:260297U6C3.96.0"),
                 "BUNDESVERWALTUNGSGERICHT\n\nURTEIL\n\nIn der Verwaltungsstreitsache\n\nGründe:\n\nI.")
        self.assertEqual(d["ext"]["catalogue"]["ids"],
                         [["ecli", "ECLI:DE:BVerwG:1997:260297U6C3.96.0"], ["docket", "6 C 3.96"]])

    def test_fr_several_numbers(self):
        d = emit("fr-cass", dict(case_number="94-11108; 94-13015", official_identifier="JURITEXT000007035114"),
                 "Attendu que")
        self.assertEqual(d["ext"]["catalogue"]["ids"],
                         [["official_id", "JURITEXT000007035114"], ["docket", "94-11108"], ["docket", "94-13015"]])

    def test_empty_row_no_ext(self):
        d = emit("fr-cass", dict(case_number="", official_identifier=""), "Attendu que")
        self.assertNotIn("ext", d)

    def test_held_rows_every_case_number_yields_a_catalogue_docket(self):
        # the first 200 rows of each held catalogue: each case number with a digit is carried
        for court in COURTS:
            p = os.path.join(CORPORA, court, "decisions.csv")
            if not os.path.exists(p) or os.path.exists(os.path.join(CORPORA, court, "SEALED.md")):
                continue
            csv.field_size_limit(1 << 30)
            with open(p, newline="", encoding="utf-8") as fh:
                for r in itertools.islice(csv.DictReader(fh), 200):
                    rec = run.record(court, r)
                    cat = run.adapter.catalogue_ids(rec)
                    for v in run.adapter._dockets(rec):
                        self.assertIn(["docket", v], cat["ids"], (court, r["decision_id"]))
                    oi = (r.get("official_identifier") or "").strip()
                    if oi:
                        self.assertIn(oi, [v for _, v in cat["ids"]], (court, r["decision_id"]))


if __name__ == "__main__":
    unittest.main()
