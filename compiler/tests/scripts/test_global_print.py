"""Keep source spelling even when the designation key ignores typography."""
import unittest
import importlib.util


class Printed(unittest.TestCase):
    cases = (
        ("ar-Arab/1", "المادة ١٢"), ("fa-Arab/1", "ماده ۱۲"),
        ("he-Hebr/1", "סעיף 12"), ("el-Grek/1", "Άρθρο 12"),
        ("ru-Cyrl/1", "Статья 12"), ("am-Ethi/1", "አንቀጽ ፲፪"),
        ("ne-Deva/1", "धारा १२"), ("hi-Deva/1", "धारा १२"),
        ("th-Thai/1", "มาตรา ๑๒"), ("ko-Kore/1", "제 12조"),
    )

    def check(self, gap):
        if not importlib.util.find_spec("compiler.frontends") or not importlib.util.find_spec("compiler.frontends.scripts"):
            self.skipTest("Scripts adapter required")
        from compiler.frontends.scripts import hook
        for gid, source in self.cases:
            raw = source.replace(" ", gap)
            with self.subTest(grammar=gid, gap=gap):
                r = hook.designation(gid, "## " + raw + " : ...")
                self.assertIsNotNone(r)
                self.assertEqual((r.label, r.raw), ("12", raw))
                self.assertEqual(hook.designation(gid, r.raw).label, "12")

    def test_plain(self):
        self.check(" ")

    def test_space(self):
        self.check('\u00a0')

    def test_rtl(self):
        self.check('\u200f ')

    def test_double(self):
        self.check("  ")

    def test_decomposed_heading(self):
        from compiler.frontends.scripts import hook, labels
        import unicodedata
        raw = unicodedata.normalize('NFD', 'Άρθρο\u2009 12')
        r = hook.designation('el-Grek/1', '## **' + raw + '** : title')
        self.assertEqual(r.raw.encode(), raw.encode())
        self.assertEqual(labels.canon('el-Grek/1', r.raw), '12')
