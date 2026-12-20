"""Don't infer a profile inventory policy from a positive match in one shard."""
from unittest import TestCase

if __package__:
    from .profile_closure import inventory
else:
    from profile_closure import inventory


class ProfileClosure(TestCase):
    def test_import_versus_materialized(self):
        self.assertEqual(inventory('taxast/1', ['a'], ['a'], None), ('source', set(), set()))
        self.assertEqual(inventory('taxast/1', ['a', 'b'], ['a'], ['b']),
                         ('source+text', set(), set()))

    def test_also_check_untransformed_alias_and_empty_table(self):
        for texts in (['a'], []):
            self.assertEqual(inventory('taxast/1', ['a'], ['a'], texts),
                             ('source+text', set(), set()))

    def test_same_total_not_same_closure(self):
        self.assertEqual(inventory('taxast/1', ['a', 'c'], ['a'], ['b']),
                         ('source+text', {'b'}, {'c'}))

    def test_no_silent_extension_to_other_families(self):
        for profile in ('taxast/2', None, ''):
            self.assertEqual(inventory(profile, ['a', 'b'], ['a'], ['b']),
                             ('source', set(), {'b'}))

    def test_dont_fall_back_on_nearer_set(self):
        self.assertEqual(inventory('taxast/1', ['a'], ['a'], ['b']),
                         ('source+text', {'b'}, set()))
