"""A provision-key set can stay unchanged while its addresses move."""
import unittest

if __package__:
    from .retained_slots import inspect_slots
else:
    from retained_slots import inspect_slots


class RetainedSlots(unittest.TestCase):
    def test_swapped_addresses_are_not_turnover(self):
        before = [('p:1', 'a', 'ca'), ('p:2', 'b', 'cb')]
        after = [('p:2', 'a', 'ca'), ('p:1', 'b', 'cb')]
        counts, example = inspect_slots(before, after)
        self.assertEqual(dict(counts), {'retained': 2, 'both': 2, 'exchanged': 2})
        self.assertEqual(example['exchanged'], ('p:1', 'a', 'ca', 'b', 'cb', 'p:2'))

    def test_old_address_copied_twice_is_not_a_clean_exchange(self):
        before = [('p:1', 'a', 'ca'), ('p:2', 'b', 'cb')]
        after = [('p:1', 'b', 'cb'), ('p:2', 'a', 'ca'), ('p:3', 'a', 'ca')]
        counts, _ = inspect_slots(iter(before), iter(after))
        self.assertEqual(counts['exchanged'], 0)
        self.assertEqual(counts['both'], 2)

    def test_changed_keys_cannot_mimic_one_to_one_swap(self):
        before = [('p:1', 'a', 'ca'), ('p:2', 'b', 'cb')]
        after = [('p:1', 'b', 'cb'), ('p:3', 'a', 'ca')]
        self.assertEqual(dict(inspect_slots(before, after)[0]), {'retained': 1, 'both': 1})

    def test_classify_ambiguity_absence_and_repairs(self):
        old = [(k, 'a', 'c') for k in '123456']
        new = [old[0], old[0], ('2', '-', 'c'), ('3', 'b', 'c'),
               ('4', 'a', 'other'), ('5', 'a', 'c'), ('6', 'b', 'c')]
        counts, _ = inspect_slots(old + [old[5]], new)
        self.assertEqual(dict(counts), {'retained': 6, 'repeated': 2, 'incomplete': 1,
                                        'label': 1, 'content': 1, 'same': 1})
