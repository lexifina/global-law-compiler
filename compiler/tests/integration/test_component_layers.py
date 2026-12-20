"""Multipart holdings: every referenced layer must be in the rendition."""
import unittest

from component_layers import layer_keys


class Components(unittest.TestCase):
    def test_fallback(self):
        self.assertEqual(layer_keys({'text': 'x'}), ('x',))
        self.assertEqual(layer_keys({}, 'inline'), ('inline',))

    def test_multipart(self):
        # Preserve order and multiplicity for the cross-family comparison.
        r = {'text': 'a', 'ext': {'components': [['a', 'v'], ['b', 'v'], ['a', 'v']]}}
        self.assertEqual(layer_keys(r), ('a', 'b', 'a'))
        self.assertEqual({'b', 'v', 'extra'} - set(layer_keys(r)), {'v', 'extra'})

    def test_direct(self):
        r = {'components': ['a', 'b'], 'ext': {'components': [['a', 'v']]}}
        self.assertEqual(layer_keys(r), ('a', 'b'))

    def test_no_silent_fallback(self):
        for bad in [[], [''], [None], [1], {}, None]:
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                layer_keys({'text': 'x', 'components': [bad]})
