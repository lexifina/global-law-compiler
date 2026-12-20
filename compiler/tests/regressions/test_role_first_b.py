"""Published role and party text can occur in either order."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / 'frontends'))
try:
    from importlib.util import find_spec
    from unittest import SkipTest

    if find_spec('courts_repo') is None:
        raise SkipTest('requires courts_repo checkout')
    from courts_repo import rules_in as rules
    from courts2.common import units
finally:
    sys.path.pop(0)


class RoleFirst(unittest.TestCase):
    def examine(self, label):
        data = ('---\nkey: a\n---\n# Test\n' + label + '\nORDER\nTest').encode()
        rows = rules.classify(units(data, 'line'), data, {})
        return [(data[a:b].decode(), role, data[c:d].decode())
                for _, a, b, role, c, d in rows['parties']]

    def test_role_first(self):
        for label, role in [('Petitioner', 'applicant'), ('Respondent', 'respondent'),
                            ('Appellant', 'appellant')]:
            with self.subTest(label=label):
                self.assertEqual(self.examine(label + ' :- Test प'), [('Test प', role, label)])

    def test_role_last(self):
        self.assertEqual(self.examine('Test प ..... Petitioner'), [('Test प', 'applicant', 'Petitioner')])

    def test_no_party(self):
        for line in ('Counsel for Petitioner :- Test', 'Respondent :-', 'Petitioner :- Counsel for Test'):
            self.assertEqual(self.examine(line), [])
