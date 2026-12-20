"""Two sound local chains need not form one name space."""
import unittest

if __package__:
    from .registry_union import Union
else:
    from registry_union import Union


class RegistryUnion(unittest.TestCase):
    def setUp(self):
        self.union = Union()
        self.a = {'decision': 'a/1', 'work': 'w:one', 'expression': 'x:two'}
        self.ok = {'w:one': 'work', 'x:two': 'expression'}

    def test_overlap_without_reassignment(self):
        for _ in range(2):
            self.assertFalse(self.union.bind(self.a, self.ok))

    def test_other_issuer_restarts_counter(self):
        self.union.bind(self.a, self.ok)
        self.assertEqual(self.union.bind(dict(self.a, decision='b/2'), self.ok),
                         {'reused work', 'reused expression'})

    def test_not_a_foreign_key_repair(self):
        self.union.bind(self.a, self.ok)
        self.assertEqual(self.union.bind(self.a, {'x:two': 'work'}),
                         {'absent work', 'wrong expression'})

    def test_fork_is_distinct_from_reassignment(self):
        self.union.bind(self.a, self.ok)
        other = dict(self.a, work='w:other', expression='x:more')
        self.assertEqual(self.union.bind(other, {'w:other': 'work', 'x:more': 'expression'}),
                         {'changed work', 'changed expression'})
