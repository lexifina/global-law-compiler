import random
import re
import unittest

from frontends.common.item_label import STOPS_DEFAULT, STOPS_WIDE, item_label, items

# Reference copy, verbatim from glc-f-scripts scripts/b1.py:619-640 (main 256a8e9b).
ITEM_STOP = ".\u2024\u0589"
ITEM = re.compile(r"^(\s*)(\d+(?:[" + ITEM_STOP + r"]\d+)*)([" + ITEM_STOP + r"]?)(\s*)(\S?)")
ITEM_DATE = re.compile(r"^\d{1,2}[" + ITEM_STOP + r"]\d{1,2}[" + ITEM_STOP + r"]\d{2,4}$")


def ref_item_label(t):
    m = ITEM.match(t)
    if not m or not m.group(5):
        return None
    num, stop, gap, nxt = m.group(2), m.group(3), m.group(4), m.group(5)
    if ITEM_DATE.match(num):
        return None
    if stop:
        return num + stop
    if any(c in num for c in ITEM_STOP) and gap and nxt.isalpha():
        return num
    return None


CASES = {
    "1. Text": "1.", "10.Text": "10.", "2\u2024 \u0531\u0575\u057d": "2\u2024", "3\u0589 \u0532": "3\u0589",
    "1.3.1. Item": "1.3.1.", "5.10 Text": "5.10", "  7. indented": "7.",
    "04.01.2024": None, "04.01.2024 decision": None, "1) sub": None, "7": None, "7 Text": None,
    "5.10 12": None, "Article 1.": None, "": None, "1.": None,
}


class TestItemLabel(unittest.TestCase):
    def test_cases(self):
        for line, want in CASES.items():
            self.assertEqual(item_label(line), want, line)
            self.assertEqual(ref_item_label(line), want, line)

    def test_same_as_source_rule(self):
        rng = random.Random(1539)
        alpha = list("0123456789 ..\u2024\u0589)abcX\u0531\u0966\u0964\u3002\t")
        for _ in range(20000):
            line = "".join(rng.choice(alpha) for _ in range(rng.randint(0, 12)))
            self.assertEqual(item_label(line), ref_item_label(line), repr(line))

    def test_wide_stops(self):
        self.assertIsNone(item_label("\u0967\u0964 \u0915"))
        self.assertEqual(item_label("\u0967\u0964 \u0915", STOPS_WIDE), "\u0967\u0964")
        self.assertEqual(item_label("1\u3002\u6761", STOPS_WIDE), "1\u3002")
        self.assertEqual(item_label("\uff11\uff0e\u6761", STOPS_WIDE), "\uff11\uff0e")
        self.assertEqual(item_label("\u0661\u06d4 \u0628", STOPS_WIDE), "\u0661\u06d4")
        self.assertIsNone(item_label("12\u306704\u3002", STOPS_WIDE))

    def test_dates_rejected_with_any_stop(self):
        for s in STOPS_WIDE:
            self.assertIsNone(item_label("04" + s + "01" + s + "2024", STOPS_WIDE), repr(s))

    def test_items_minimum(self):
        self.assertEqual(items(["1. a", "x", "2. b"]), [(0, "1."), (2, "2.")])
        self.assertEqual(items(["1. a", "x"]), [])
        self.assertEqual(items(["1. a"], minimum=1), [(0, "1.")])


if __name__ == "__main__":
    unittest.main()
