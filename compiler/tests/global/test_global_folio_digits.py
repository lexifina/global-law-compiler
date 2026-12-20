"""Keep printed nondecimal markers separate from decimal page counters."""
import unittest

from compiler.frontends.taxast.importer import num_key
from test_global_adjacent_quotes import CASES
from test_global_direction_matrix import CHECKS, probe
from tlg_expected import known

try:
    from compiler.frontends.pdffam import adapter
except ModuleNotFoundError as exc:
    if exc.name != "compiler.frontends.pdffam":
        raise
    adapter = None


MARKERS = ("¹", "₁", "①", "፩", "1²", "٣¹", "➊", "⑴")
ONES = ("1", "١", "۱", "１", "१", "๑")


def run_page(marker, body, at_top):
    parts = [marker, "Section 1. Scope", body, "Section 2. Effect", "Final."]
    if not at_top:
        parts.append(parts.pop(0))
    text = ("\n".join(parts) + "\n").encode()
    root, _ = adapter.build(text, [(1, 0, len(text))])
    # Line ends exclude the final LF.
    if root.span() != (0, len(text) - 1):
        raise AssertionError((root.span(), len(text) - 1))
    return root.span()


class FolioDigits(unittest.TestCase):
    def test_ordinal_contract(self):
        for x in MARKERS:
            self.assertIsNone(num_key(x))
        for x in ONES:
            self.assertEqual(num_key(x), ("d", 1))

    def test_quoted_source(self):
        for x in MARKERS + ONES:
            for edge in (("J3", "cites", "L0"), ("L2", "cites", "J2")):
                for ecli in (True, False):
                    with self.subTest(x=x, edge=edge, ecli=ecli):
                        self.assertFalse(probe(edge, x, ecli, None))
                        for fault, check in CHECKS.items():
                            self.assertIn(check, probe(edge, x, ecli, fault))

    @unittest.skipIf(adapter is None, "needs pdffam")
    def test_decimal_pages(self):
        for x in ONES:
            for top in (True, False):
                self.assertIsNotNone(run_page(x, "Text.", top))

    @unittest.skipIf(adapter is None, "needs pdffam")
    def test_printed_pages(self):
        for name, body in CASES.items():
            for x in MARKERS:
                for top in (True, False):
                    with self.subTest(frame=name, x=x, top=top):
                        run_page(x, body, top)

    @unittest.skipIf(adapter is None, "needs pdffam")
    def test_isolated_digits(self):
        for code in range(0x110000):
            x = chr(code)
            if x.isdigit() and not x.isdecimal():
                for top in (True, False):
                    run_page(x, "Text.", top)
                    parts = [x, "Scope.", "Effect."]
                    if not top:
                        parts.reverse()
                    raw = ("\n".join(parts) + "\n").encode()
                    lines = adapter.lines_of(raw)
                    i = 0 if top else len(lines) - 1
                    self.assertEqual(lines[i][2].strip(), x)
                    self.assertNotIn(i, adapter.furniture_lines(lines, [(1, 0, len(raw))]))

    @unittest.skipIf(adapter is None, "needs pdffam")
    def test_counting_folios(self):
        for one in ONES:
            raw, pages = b"", []
            for n in range(1, 7):
                start = len(raw)
                raw += ("Scope.\nEffect.\nFinal.\n" + chr(ord(one) + n - 1) + "\n").encode()
                pages.append((n, start, len(raw)))
            lines = adapter.lines_of(raw)
            self.assertEqual(len(lines), 24)
            self.assertTrue(set(range(3, 24, 4)) <= adapter.furniture_lines(lines, pages))

    def note_markers(self, suffixes):
        for one in ONES:
            for suffix in suffixes:
                for top in (True, False):
                    raw, pages = b"", []
                    x = one + suffix
                    for n in range(1, 7):
                        note = f"Substituted vide Act {n} of 2001."
                        parts = [x, note, "Scope.", "Text.", "Effect."]
                        if not top:
                            parts.reverse()
                        start = len(raw)
                        raw += ("\n".join(parts) + "\n").encode()
                        pages.append((n, start, len(raw)))
                    lines = adapter.lines_of(raw)
                    ix = set(range(0 if top else 4, 30, 5))
                    self.assertEqual({lines[i][2] for i in ix}, {x})
                    yield x, top, ix & adapter.furniture_lines(lines, pages)

    @unittest.skipIf(adapter is None, "needs pdffam")
    def test_decimal_note_markers(self):
        for x, top, moved in self.note_markers(("", "2")):
            self.assertFalse(moved, (x, top))

    @unittest.skipIf(adapter is None, "needs pdffam")
    @known("FLAG-40241")
    def test_mixed_note_markers(self):
        for x, top, moved in self.note_markers(("²", "₂", "②", "፪", "➋")):
            with self.subTest(marker=x, top=top):
                self.assertFalse(moved)
