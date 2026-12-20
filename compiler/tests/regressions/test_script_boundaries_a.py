"""Printed-label replay is distinct from matching the whole heading."""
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

    def test_overlong_decimal_designation(self):
        # A merged OCR column must not abort the entire shard.
        for lang, pattern in [('ja', '第{}条'), ('zh', '第{}条'), ('ko', '제{}조'),
                              ('hy', 'Հոդված {}'), ('ru', 'Статья {}')]:
            with self.subTest(lang=lang):
                gid = hook.LANG[lang][0]
                self.assertEqual(hook.designation(gid, pattern.format('1')).label, '1')
                self.assertIsNone(hook.designation(gid, pattern.format('1' * 4301)))

    def test_overlong_first_body_number(self):
        read = hook.lead_designation
        self.assertEqual(read("bn-Beng/1", "৪৷ ক").label, "4")
        self.assertIsNone(read("bn-Beng/1", "৪" * 4301 + "৷ ক"))
