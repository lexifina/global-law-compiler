import unittest
from compiler.ids import tombstone as t, crosswalk as x, registry, canon

class TestDates(unittest.TestCase):
    def test_dated_lookup(self):
        for digits in ["٠١٢٣٤٥٦٧٨٩","०१२३४५६७८९","๐๑๒๓๔๕๖๗๘๙","۰۱۲۳۴۵۶۷۸۹"]:
            with self.subTest(digits=digits):
                reg=registry.Registry()
                k=reg.mint("work","test",1)
                c=x.Crosswalk(reg)
                start="2024-01-01".translate(str.maketrans("0123456789",digits))
                try:
                    c.add_alias(x.alias("court","docket","1",k,{"scheme":"test","value":"1"},valid_from=start))
                except canon.IdentityError:
                    continue
                self.assertEqual(c.lookup("docket","1","2025-01-01")["targets"],[k])

    def test_clock(self):
        for stamp in ["2026-02-29T00:00:00Z","2024-01-01T25:77:00Z"]:
            with self.subTest(stamp=stamp), self.assertRaises(canon.IdentityError):
                t.tombstone("d"*64,"source",None,stamp,"first_seen_absent","licence",None,False)

    def test_lf_withdrawal(self):
        h="d"*64
        for suffix in ["", "\n"]:
            with self.subTest(suffix=suffix), self.assertRaises(canon.IdentityError):
                row=t.tombstone(h+suffix,"source",None,"2024-02-29T00:00:00Z","first_seen_absent","licence",None,False)
                t.Tombstones([row]).check_served([h])


class CanonicalPeriods(unittest.TestCase):
    def test_calendar_boundary(self):
        reg = registry.Registry()
        k = reg.mint('work', 'test', 1)
        c = x.Crosswalk(reg)
        args = ('court', 'docket', '1', k, {'scheme':'test','value':'1'})
        c.add_alias(x.alias(*args, valid_from='2024-01-01', valid_to='2025-01-01'))
        for at, expected in [('2023-12-31', []), ('2024-01-01', [k]),
                             ('2025-01-01', [k]), ('2025-01-02', [])]:
            self.assertEqual(c.lookup('docket', '1', at)['targets'], expected)
        for digits in ['٠١٢٣٤٥٦٧٨٩','०१२३४५६७८९','๐๑๒๓๔๕๖๗๘๙','۰۱۲۳۴۵۶۷۸۹']:
            day = '2024-01-01'.translate(str.maketrans('0123456789',digits))
            for field in ['valid_from', 'valid_to', 'at']:
                with self.subTest(day=day, field=field):
                    with self.assertRaises(canon.IdentityError) as err:
                        if field == 'at':
                            c.lookup('docket', '1', day)
                        else:
                            x.alias(*args, **{field:day})
                    self.assertEqual(err.exception.code, 'alias_date')
