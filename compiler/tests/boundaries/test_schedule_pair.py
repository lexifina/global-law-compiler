"""Parallel appropriation tables; references and replacements are not titles."""
import unittest

from compiler.frontends.common.boundaries import split_points


class Tables(unittest.TestCase):
    pre = 'Forms part of this Ordinance.\r\n'
    first = (' ' * 52 + 'SCHEDULE 1\r\n (Section 2)\r\n'
             'CONSOLIDATED FUND - RECURRENT EXPENDITURE\r\n'
             'HEAD                   AMOUNT\r\n   TOTAL FUND           290,014,177.41\r\n')
    second = (' ' * 50 + 'SCHEDULE 2\r\n\r\n (Section 3)\r\n'
              'DEVELOPMENT FUND - CAPITAL EXPENDITURE\r\n'
              'HEAD                   AMOUNT\r\n   TOTAL FUND           235,050,280\r\n')

    def test_matched(self):
        for cc in ('s:tc-turks-and-caicos', 'TC', 'GB'):
            pts = split_points(self.pre+self.first+self.second, 'en', cc)
            self.assertEqual(pts, ((len(self.pre.encode()),'annex'),
                                   (len((self.pre+self.first).encode()),'annex')))

    def test_not_matched(self):
        for old,new in [('SCHEDULE 2','SCHEDULE 3'), ('Section 3','Section 2'),
                        ('SCHEDULE 2','SCHEDULE 2 applies'), ('235,050,280','TBD'),
                        (' ' * 50,' '), ('SCHEDULE 2','“SCHEDULE 2'), ('FUND -','fund -')]:
            pts = split_points(self.pre+self.first+self.second.replace(old,new),'en','TC')
            self.assertEqual(pts, ((len(self.pre.encode()), 'annex'),))
        for prefix in ('“Quoted schedule.\n','The following is substituted.\n“Text.\n'):
            self.assertFalse(split_points(prefix+self.first+self.second+'”', 'en','TC'))
