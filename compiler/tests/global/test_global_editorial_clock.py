"""Commencement table with a publisher-editable final column.

Curated segments, not a table parser. Keep application conditions in enacted
text, and keep the separately marked display date in source evidence only.
"""
import unittest
from compiler.ids import keys, spans
from test_global_calendars import PAIRS


class EditorialClock(unittest.TestCase):
    def test_display_only_change(self):
        for frame, years in PAIRS.items():
            with self.subTest(frame=frame):
                sources, expressions = set(), set()
                for year in years:
                    rule = '§§ 3–8 | by order, otherwise after six months'
                    raw = (rule + ' | ' + year).encode()
                    h = keys.text_key(raw)
                    sources.add(keys.source_key(raw))
                    cut = len(rule.encode())
                    self.assertEqual(spans.check_span((h, cut + 3, len(raw)), {h: raw}), year.encode())
                    words = keys.enacted_text({h: raw}, [(h, 0, cut)])
                    self.assertEqual(words, rule)
                    expressions.add(keys.pexpr_key(words))
                    self.assertNotEqual(keys.pexpr_key(words), keys.pexpr_key(rule.split(',')[0]))
                self.assertEqual((len(sources), len(expressions)), (2, 1))
