"""A docket need not identify the same decision twice, even on one date."""
import unittest

if __package__:
    from .official_owners import OfficialOwners
else:
    from official_owners import OfficialOwners


class Docket(unittest.TestCase):
    def setUp(self):
        self.ids = OfficialOwners()
        self.add = self.ids.add
        self.alias = ['docket', '12/34']
        self.add('one', self.alias, 'a', '2000-01-01')

    def test_issuer_type_and_full_value_are_material(self):
        for issuer, name in [('two', self.alias), ('one', ['other', '12/34']),
                             ('one', ['docket', '12/034'])]:
            self.add(issuer, name, 'b', '2000-01-01')
        self.assertEqual(self.ids.unique('one', self.alias), 'a')
        self.assertIsNone(self.ids.unique('missing', self.alias))
        self.assertEqual(self.ids.conflicts(), {})

    def test_count_distinct_owners_not_repeat_rows(self):
        for _ in range(3):
            self.add('one', self.alias, 'a', '2000-01-01')
            self.add('one', self.alias, 'b', '2001-01-01')
        self.assertIsNone(self.ids.unique('one', self.alias))
        self.assertEqual(list(self.ids.conflicts().values()), [{'a', 'b'}])
        self.assertEqual(self.ids.same_day(), set())

    def test_date_filter_cannot_prove_an_owner(self):
        self.add('one', self.alias, 'b', '2000-01-01')
        self.assertEqual(len(self.ids.same_day()), 1)
        self.assertIsNone(self.ids.unique('one', self.alias))

    def test_no_assumed_date(self):
        self.add('one', self.alias, 'b', None)
        self.add('one', self.alias, 'c', None)
        self.assertEqual(self.ids.same_day(), set())
        self.assertIsNone(self.ids.unique('one', self.alias))
