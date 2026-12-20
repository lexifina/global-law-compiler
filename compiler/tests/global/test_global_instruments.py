"""Synthetic mixed-instrument evidence. Not a resolver or a date-of-law oracle."""
import unittest
from compiler.ids import crosswalk, keys, registry, spans


class Instruments(unittest.TestCase):
    def test_scoped_fragments(self):
        text = '„art. 88 ust. 3a aktu A oraz art. 88–90 i 97 dyrektywy B”'
        blob = text.encode()
        key = keys.text_key(blob)
        parts = ['art. 88 ust. 3a', 'aktu A', 'art. 88–90', '97', 'dyrektywy B']
        previous = 0
        for part in parts:
            start = text.index(part)
            a, b = spans.chars_to_bytes(blob, start, start + len(part))
            self.assertGreater(a, previous)
            self.assertEqual(spans.check_span((key, a, b), {key: blob}), part.encode())
            previous = b

    def test_edition_only_alias(self):
        reg = registry.Registry()
        target = reg.mint('work', 'fixture', 1)
        cw = crosswalk.Crosswalk(reg)
        cw.add_alias(crosswalk.alias('publisher', 'edition', 'B-25', target,
                     {'scheme': 'fixture', 'value': 'B-25'}, valid_from='2025-04-14'))
        for day in ['2012-01-12', '2013-04-23', '2014-06-06', '2017-03-07',
                    '2018-05-10', '2023-02-21', '2025-04-13']:
            with self.subTest(day=day):
                self.assertEqual(cw.lookup('edition', 'B-25', day)['targets'], [])
        self.assertEqual(cw.lookup('edition', 'B-25', '2025-04-14')['targets'], [target])
