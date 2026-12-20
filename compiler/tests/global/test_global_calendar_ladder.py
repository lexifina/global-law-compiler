"""Shape alone cannot decide whether three dotted integers belong in the tree."""
import unittest
from unittest.mock import patch

from compiler.frontends.common.item_label import STOPS_WIDE, item_label, items
from test_global_opinion_quote import probe, CASES, CHECKS
from tlg_expected import known


DIGITS = ('0123456789', '٠١٢٣٤٥٦٧٨٩', '۰۱۲۳۴۵۶۷۸۹', '०१२३४५६७८९',
          '๐๑๒๓๔๕๖๗๘๙', '０１２３４５６７８９')


def render(number, i):
    return number.translate(str.maketrans(DIGITS[0], DIGITS[i % len(DIGITS)])).replace(
        '.', STOPS_WIDE[i % len(STOPS_WIDE)])


class CalendarLadder(unittest.TestCase):
    def test_same_bytes_under_different_owners(self):
        for i, (frame, marker) in enumerate(list(CASES.items())):
            prefix = render('1.2.12.', i)
            with self.subTest(frame=frame), patch.dict(CASES, {frame: prefix+' '+marker}):
                self.assertFalse(probe(frame, None))
                for fault, check in CHECKS.items():
                    self.assertIn(check, probe(frame, fault))

    @known('FLAG-40274')
    def test_continuing_items(self):
        for i in range(42):
            # A continuous sibling run with a parent prefix, not three dates.
            labels = [render('1.2.'+str(n)+'.', i) for n in range(8, 13)]
            with self.subTest(alphabet=i % 6, stop=i % 7):
                self.assertEqual(items([s+' Text' for s in labels], STOPS_WIDE),
                                 list(enumerate(labels)))

    @known('FLAG-40274')
    def test_year_first(self):
        for i in range(42):
            with self.subTest(alphabet=i % 6, stop=i % 7):
                self.assertIsNone(item_label(render('2024.02.29', i)+' Date of issue', STOPS_WIDE))

    def test_day_first_control(self):
        for i in range(42):
            self.assertIsNone(item_label(render('29.02.2024', i)+' Date of issue', STOPS_WIDE))


class DisplayCopy(unittest.TestCase):
    @known("FLAG-40275")
    def test_repeated_display_is_transparent_to_sequence(self):
        try:
            from compiler.frontends.scripts import b1
        except ModuleNotFoundError as exc:
            if exc.name not in ("glcv", "pyarrow"):
                raise
            self.skipTest("scripts front end dependencies not installed")
        labels = [f"11.10.{n}." for n in range(8, 12)]
        text = "\n\n".join(f"## {s}\n\n{s} Текст" for s in labels)
        self.assertEqual([s for _, s in b1._items(text.encode())], labels)

    @known("FLAG-40277")
    def test_children_do_not_end_parent_sequence(self):
        try:
            from compiler.frontends.scripts import b1
        except ModuleNotFoundError as exc:
            if exc.name not in ("glcv", "pyarrow"):
                raise
            self.skipTest("scripts front end dependencies not installed")
        labels = [f"5.3.{n}." for n in range(8, 12)]
        blocks = [f"## {s}\n\n{s} Текст" for s in labels]
        blocks[0] += "\n\n## 1)\n\n1) Первый\n\n## 2)\n\n2) Второй"
        got = b1._items("\n\n".join(blocks).encode())
        self.assertEqual([s for _, s in got if s.startswith("5.3.")], labels)
