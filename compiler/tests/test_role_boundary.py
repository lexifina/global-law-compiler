"""Strict UTF-8 alone still accepts a truncated role label (20155, 20157)."""
import unittest

from fixtures.synth import Builder, N, loc, build
from glcv import checks, court


def score(label, evidence, shared=False):
    raw = (label + ("\n" if shared else ": ") + "X").encode()
    b = Builder()
    h = b.text(*b.source(raw, "header.txt"), raw)
    root = (0, len(raw))
    name = loc(raw, "X")
    party = N("party", name if shared else root)
    _, nodes = b.tree("w:test/1", "2020-01-01", h,
                      N("decision", root, [N("header", root, [party])]))
    node = next(k for k, n in nodes.items() if n["kind"] == "party")
    b.add("party", dict(node=node, name_span=[h, *name], role="other",
                        role_raw=[h, *loc(raw, evidence)]))
    return court.k03_parties(checks.Index(b.finish()))


class RoleBoundary(unittest.TestCase):
    def test_left_pad(self):
        for word in ("DAVALI", "MÜDAHİL", "Davacı"):
            with self.subTest(word=word):
                got = score("T ( " + word + " )", " " + word[:-1])
                self.assertFalse(got["ok"])
                self.assertEqual((got["num"], got["den"]), (0, 1))

    def test_plain_label(self):
        word = "Hageja"
        for cut in range(1, len(word)):
            for part in (word[:cut], word[cut:]):
                with self.subTest(part=part):
                    self.assertFalse(score(word, part)["ok"])

    def test_combining(self):
        lead = "Mu\u0308dahil"
        self.assertTrue(score(lead, lead)["ok"])
        self.assertFalse(score(lead, "Mu")["ok"])
        self.assertFalse(score(lead, "dahil")["ok"])

    def test_separators_and_shared_heading(self):
        for lead, part in [("T ( DAVALI )", "DAVALI"), ("T ( DAVALI )", "( DAVALI )"),
                           ("DAVALI", "DAVALI"), ("DAVACI/1", "DAVACI"),
                           ("甲原告", "原告"), ("Y: MÜDAHİL", "MÜDAHİL")]:
            for shared in (False, True):
                with self.subTest(part=part, shared=shared):
                    self.assertTrue(score(lead, part, shared)["ok"])
        self.assertTrue(court.k03_parties(checks.Index(build()))["ok"])
