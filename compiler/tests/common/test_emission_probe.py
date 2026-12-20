import unittest
from frontends.common.emission_probe import check_emissions


class EmissionTest(unittest.TestCase):
    def test_order_and_held(self):
        got = check_emissions(iter(['a', 'b', 'c']), iter([('b', None), ('c', 'v'), ('a', 'u')]),
                              iter(['b']), iter(['v', 'u']))
        self.assertEqual(got, {'a': 'u', 'b': None, 'c': 'v'})

    def test_all_held(self):
        self.assertEqual(check_emissions(['a'], [('a', None)], ['a'], []), {'a': None})

    def test_replay_binding(self):
        def replay(x, y):
            return check_emissions('ab', [('a', x), ('b', y)], [], 'uv')
        self.assertNotEqual(replay('u', 'v'), replay('v', 'u'))

    def test_faults(self):
        ok = [['a', 'b'], [('a', 'u'), ('b', None)], ['b'], ['u']]
        for index, cases in enumerate((
            [['a'], ['a', 'b', 'a'], ['a', 'b', 'c'], ['', 'b'], [None, 'b'], []],
            [[('a', 'u')], [('a', 'u'), ('a', 'u'), ('b', None)], [('a', 'u'), ('b', '')],
             [('c', 'u'), ('b', None)], [('a', 'u'), ('b', False)], [('a', 'v'), ('b', None)]],
            [[], ['a'], ['b', 'b'], ['b', 'c'], ['b', None]],
            [[], ['v'], ['u', 'u'], ['u', None], ['u', 'v']],
        )):
            for fault in cases:
                args = ok.copy()
                args[index] = fault
                with self.subTest(index=index, fault=fault), self.assertRaises(ValueError):
                    check_emissions(*args)

    def test_two_inputs_one_tree(self):
        with self.assertRaises(ValueError):
            check_emissions('ab', [('a', 'u'), ('b', 'u')], [], ['u'])
