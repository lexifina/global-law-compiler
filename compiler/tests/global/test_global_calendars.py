"""Printed year candidates are not validity bounds. No calendar conversion."""
import unittest
from compiler.ids import canon, crosswalk, keys, registry, spans


PAIRS = {
    'jp': ('平成二十四年', '昭和六十年'),
    'il': ('התשמ"א', 'התשמ"ב'),
    'th': ('พ.ศ. ๒๕๖๒', 'พ.ศ. ๒๕๖๓'),
    'ir': ('1310 شمسی', '۱۳۱۱ شمسی'),
    'et': ('2018 ዓ.ም', '2019 ዓ.ም'),
    'sa': ('1442هـ', '١٤٤٣هـ'),
}


class PrintedYears(unittest.TestCase):
    def test_repeated_mentions(self):
        for calendar, (first, second) in PAIRS.items():
            with self.subTest(calendar=calendar):
                text = '§ publication: {}; commencement: {}; «{}»'.format(
                    first, second, first)
                raw = text.encode()
                key = keys.text_key(raw)
                cursor = 0
                for value in (first, second, first):
                    start = text.index(value, cursor)
                    cursor = start + len(value)
                    a, b = spans.chars_to_bytes(raw, start, cursor)
                    self.assertEqual(a, len(text[:start].encode()))
                    self.assertEqual(value.encode(), spans.check_span(
                        (key, a, b), {key: raw}))
                self.assertNotEqual(keys.pexpr_key(text), keys.pexpr_key(
                    text.replace(second, first)))

    def test_no_implicit_date(self):
        reg = registry.Registry()
        k = reg.mint('work', 'test', 1)
        cw = crosswalk.Crosswalk(reg)
        args = ('court', 'docket', '1', k, {'scheme': 'test', 'value': '1'})
        cw.add_alias(crosswalk.alias(*args, valid_from='2024-01-01'))
        for pair in PAIRS.values():
            for marker in pair:
                for field in ('valid_from', 'valid_to', 'at'):
                    with self.subTest(marker=marker, field=field):
                        with self.assertRaises(canon.IdentityError) as caught:
                            if field == 'at':
                                cw.lookup('docket', '1', marker)
                            else:
                                crosswalk.alias(*args, **{field: marker})
                        self.assertEqual('alias_date', caught.exception.code)
        self.assertEqual([k], cw.lookup('docket', '1', '2024-01-01')['targets'])


class Printed(unittest.TestCase):
    def test_token_scope(self):
        for value, marks in [('፳፻፲፭', ('ዓ.ም.', 'ዓ/ም')), ('תשפ״ד', ('שנת', 'ש׳')),
                             ('١٤٤٢', ('هـ','م')), ('۱۴۰۲', ('شمسی','قمری')),
                             ('元年', ('平成','令和')), ('๒๕๖๖', ('พ.ศ.', 'ค.ศ.')),
                             ('2024', ('published','effective')), ('premier', ('article','alinéa')),
                             ('2', ('bis','ter','quater')), ('٣', ('\u200e','\u200f'))]:
            with self.subTest(value=value):
                seen = set()
                for mark in marks:
                    prefix = '§ → ' + value + ' / '
                    text = prefix + mark + ' «' + value + '»'
                    seen.add(keys.pexpr_key(text))
                    b = text.encode()
                    h = keys.text_key(b)
                    ab = spans.chars_to_bytes(b, len(prefix), len(prefix+mark))
                    self.assertEqual(mark.encode(), spans.check_span((h,*ab), {h:b}))
                self.assertEqual(len(seen), len(marks))
