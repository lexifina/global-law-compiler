"""Internal punctuation can distinguish two provisions of the same instrument."""
import unittest
from tlg_expected import known
from unittest.mock import patch
import test_global_citation_chain as fixtures
from test_global_quote_owner import CASES


def check(number, other, field, context, opinion, ecli):
    run = fixtures.run_all

    def plant(bundle):
        row = bundle.rows("reference")[1]  # J3 opinion -> L2
        assert row["target_path"] == "#art:" + number
        row[field] = "#art:" + other
        return run(bundle)

    with patch.object(fixtures, "run_all", plant):
        return [r["check"] for r in fixtures.chain(number, opinion, ecli, alternate_roles=True,
                                                  context=context)]


class Separator(unittest.TestCase):
    @known("FLAG-40160")
    def test_no_silent_flattening(self):
        for i, (name, context) in enumerate(CASES.items()):
            digits = ("12", "١٢", "१२", "๑๒", "۱۲", "１２")[i % 6]
            a, b = digits, ".".join(digits)
            if i % 2:
                a, b = b, a
            mode = (None, "individual", "lead")[i % 3], i % 2 == 0
            with self.subTest(name=name, control=True):
                self.assertFalse(check(a, a, "target_path", context, *mode))
            for field in ("target_path", "range_end"):
                with self.subTest(name=name, field=field):
                    self.assertIn("C05_references", check(a, b, field, context, *mode))
