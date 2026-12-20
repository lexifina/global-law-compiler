"""Consumer tests for the shared span helper; run against the provider overlay.

The label argument alone is not evidence of a printed lead. Check the text
supplied to identity, not merely the bytes kept in the source tree.
"""
import unittest
from compiler.ids.keys import enacted_text, text_key, pexpr_key
from test_global_quote_owner import CASES

try:
    from compiler.frontends.common.enacted_spans import enacted_spans
except ModuleNotFoundError as error:
    if error.name not in ("compiler.frontends.common", "compiler.frontends.common.enacted_spans"):
        raise
    enacted_spans = None


def read(body, label, **kwargs):
    pre = "外\n".encode()
    data = pre + body.encode() + b"\nend"
    th = text_key(data)
    spans = enacted_spans(data, th, (th, len(pre), len(data)-4), label, **kwargs)
    return enacted_text({th: data}, spans)


def cases(label):
    return {
        "printed": (label + ": 5%\nterm", label, {}, "5% term"),
        "counted": ("Rate 5%\nterm", None, {}, "Rate 5% term"),
        "decimal": (label + ": .5%", label, {}, ".5%"),
        "unicode": (label + "：５%", label, {"separators": "：".encode()}, "５%"),
        "embedded": ("Repeal «" + label + "»", label, {}, "Repeal «" + label + "»"),
    }


@unittest.skipIf(enacted_spans is None, "needs shared enacted_spans provider")
class Anchor(unittest.TestCase):
    def test_words(self):
        for frame, label in CASES.items():
            for scenario, (body, supplied, options, expected) in cases(label).items():
                with self.subTest(frame=frame, scenario=scenario):
                    self.assertEqual(read(body, supplied, **options), expected)

    def test_date_digit(self):
        for digit in "2٢۲２२๒":
            with self.subTest(digit=digit):
                def key(first):
                    return pexpr_key(read(first + " on " + digit + "005.", digit))
                self.assertNotEqual(key("Applies"), key("Expires"))

    def test_rate_change(self):
        for label in CASES.values():
            with self.subTest(label=label):
                def key(rate):
                    return pexpr_key(read(label + ": " + rate, label))
                self.assertNotEqual(key(".5%"), key("5%"))
