"""Printed-label replay is distinct from matching the whole heading (FLAG-10206, 10207, 10208; tester regression 9fad279 kept as written)."""
import unittest

try:
    from compiler.frontends.scripts import hook, labels, numerals
except ModuleNotFoundError as exc:
    if exc.name not in ("compiler.frontends", "compiler.frontends.scripts"):
        raise
    raise unittest.SkipTest("scripts family not mounted") from exc


class ScriptBoundaries(unittest.TestCase):
    def test_raw_replay(self):
        for gid, line, lead in [("dv-Thaa/1", "27. ދައުލަތުގެ", False),
                                ("bn-Beng/1", "৪১৷ (১) কোম্পানী", True),
                                ("bn-Beng/1", "[^88][২৭৷ x", True)]:
            with self.subTest(line=line):
                got = (hook.lead_designation if lead else hook.designation)(gid, line)
                self.assertIsNotNone(got)
                self.assertTrue(line.startswith(got.raw))
                self.assertTrue(labels.roundtrip_ok(gid, got.raw, got.label))
        self.assertIsNone(hook.designation("dv-Thaa/1", "27. Latin text"))

    def test_paired_brackets(self):
        self.assertEqual(labels.canon("dv-Thaa/1", "(ހ)"), "%DE%80")
        for malformed in ["(ހ(", ")ހ)"]:
            with self.subTest(raw=malformed):
                self.assertIsNone(labels.canon("dv-Thaa/1", malformed))

    def test_roman_documented_upper_bound(self):
        self.assertTrue(numerals.roman_ok("MMMCMXCIX"))
        self.assertFalse(numerals.roman_ok("MMMM"))


def test_raw_replay_negatives_and_mirror():
    from compiler.frontends.scripts import labels, numerals
    # the isolated raw must match whole: trailing text or a Latin tail is not a designation
    assert not labels.roundtrip_ok("dv-Thaa/1", "27. Latin", "27")
    assert not labels.roundtrip_ok("dv-Thaa/1", "27.", "28")
    assert not labels.roundtrip_ok("bn-Beng/1", "৪১৷ x", "41")
    assert labels.canon_raw("en-Latn/1", "27.") is None if "en-Latn/1" in labels.GRAMMARS else True
    # heading detection unchanged: a bare "27." is still not a dv heading
    assert labels.parse("dv-Thaa/1", "27.") is None
    # mirrored right-to-left publisher order stays readable
    assert labels.canon("dv-Thaa/1", ")ހ(") == "%DE%80"
    # roman range 1..3999, checked before formatting
    for bad in ["", "MMMM", "mmmm", "IIII", "VX"]:
        assert not numerals.roman_ok(bad), bad
    for good in ["I", "iv", "MMMCMXCIX"]:
        assert numerals.roman_ok(good), good
