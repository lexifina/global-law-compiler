"""Printed labels: distinguish an insertion from a range or ordinal."""
import unittest
from tlg_expected import known
from unittest.mock import patch
from test_global_printed_id import frontend


FORMS = ("10BIS", "29 sexies", "6 quater", "4e")


class Scope(unittest.TestCase):
    @known("FLAG-40177")
    def test_insert(self):
        labels = frontend("multilang.labels")
        for raw, tail in (("Art. 10BIS", ". Objet."), ("Art. 29 sexies", ". Suite."),
                          ("Artikel 6 quater", ""), ("Art. 4 BIS", ". Objet.")):
            with self.subTest(raw=raw):
                item = labels.heading(raw + tail)
                self.assertIsNotNone(item)
                self.assertEqual((item["label_raw"], item["key"]), (raw, raw.split(" ", 1)[1].replace(" ", "").lower()))

    def test_range(self):
        labels = frontend("multilang.labels")
        for line in ("Art. 5 bis 7 - Diese Artikel", "Artikel 6 bis 8 Die Artikel"):
            self.assertNotIn((labels.heading(line) or {}).get("key"), {"5bis", "6bis"})

    def test_stem(self):
        ch = frontend("multilang.ch_labels")
        for letter in ("", "d", "e", "f"):
            self.assertEqual(ch.stem_key("art-4" + ("-" if letter else "") + letter),
                             ("art:4" + letter, None))

    def test_cz(self):
        f = frontend("courts.families.fam_cz")
        j = frontend("courts.families.jx")
        for end in ("1", "1a"):
            token = "ECLI:CZ:US:2024:III.US.1.24." + end
            t = "« " + token + " »."
            self.assertEqual([t[m["start"]:m["end"]] for m in j.citations(t, f.leg, f.case)], [token])

    def check_fr(self, scan):
        for ident in FORMS:
            token = "article " + ident
            self.assertEqual(scan("« " + token + " »."), [token])

    def test_family(self):
        f = frontend("courts.families.fam_fr")
        j = frontend("courts.families.jx")
        self.check_fr(lambda t: [t[m["start"]:m["end"]] for m in j.citations(t, f.leg, f.case)
                                 if m["type"] == "leg"])

    def test_pilot(self):
        p = frontend("p6courts.cites")
        self.check_fr(lambda t: [t[a:b] for a, b, _, k, _ in p.find("fr-cass", t) if k == "legislation"])

    def test_transfer(self):
        from test_global_opinion_quote import CASES, CHECKS, probe
        for i, (frame, marker) in enumerate(list(CASES.items())):
            with self.subTest(frame=frame), patch.dict(CASES, {frame: marker + " · " + FORMS[i % 4]}):
                self.assertFalse(probe(frame, None))
                for fault, check in CHECKS.items():
                    self.assertIn(check, probe(frame, fault))

    def test_swiss_standalone(self):
        ch = frontend("multilang.ch_labels")
        for number in ("25 bis", "32 bis", "4e"):
            self.assertEqual(ch.head_label("# Art. " + number), "Art. " + number)

    @known("FLAG-40178")
    def test_swiss_range_transfer(self):
        ch = frontend("multilang.ch_labels")
        # A German grouped heading is not a standalone inserted article.
        self.assertNotEqual(ch.head_label("# Art. 5 bis 7"), "Art. 5 bis")
