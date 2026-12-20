"""Never project a primary acquisition mismatch onto the entire instrument."""
import unittest

if __package__:
    from . import component_layers as layers
else:
    import component_layers as layers


class Bindings(unittest.TestCase):
    def test_primary_miss_other_hit(self):
        owners = {'a': {'other': 'd1'}, 'b': {'main': 'd2'}}
        self.assertEqual(layers.binding(('a', 'b'), 'main', 'd2', owners), 'other')

    def test_equal_digest_is_not_equal_acquisition(self):
        tx = {'a': {'other': 'd1'}, 'b': {'separate': 'd2'}}
        self.assertEqual(layers.binding(('a', 'b'), 'main', 'd2', tx), 'alias_candidate')
        self.assertEqual(layers.binding(('a', 'b'), 'main', 'd3', tx), 'outside')

    def test_envelope_with_unregistered_raw_blob(self):
        tx = {'a': {'main': 'raw', 'extra': 'd2'}}
        self.assertEqual(layers.binding(('a', 'raw'), 'main', 'raw', tx), 'first')
        self.assertEqual(layers.binding(('a', 'raw'), 'missing', 'raw', tx), 'incomplete')

    def test_conflict_even_if_first_matches(self):
        tx = {'a': {'main': 'd1'}, 'b': {'main': 'd2'}}
        self.assertEqual(layers.binding(('a', 'b'), 'main', 'd1', tx), 'conflict')
        for args in [((), 'main', 'd1'), (('a',), None, 'd1'), (('a',), 'main', None)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                layers.binding(*args, tx)
