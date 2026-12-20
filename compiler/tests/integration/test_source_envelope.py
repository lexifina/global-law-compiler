"""Do not drop a substantive layer to align two generations."""
import unittest

from source_envelope import anchor


class SourceEnvelope(unittest.TestCase):
    def test_add_markup_layer(self):
        old = anchor('w', ('plain',), ['raw'])
        self.assertEqual(old, anchor('w', ('plain', 'raw'), ['raw']))

    def test_source_and_work_scoped(self):
        x = anchor('w', ('plain',), ['raw'])
        self.assertNotEqual(x, anchor('v', ('plain',), ['raw']))
        self.assertNotEqual(x, anchor('w', ('plain',), ['other']))
        self.assertNotEqual(x, anchor('w', ('raw',), ['raw']))

    def test_any_other_addition_refused(self):
        for layers in [('raw', 'plain'), ('plain', 'b'), ('plain', 'raw', 'raw'),
                       ('plain', 'plain'), ('raw', 'raw'), ()]:
            with self.subTest(layers=layers), self.assertRaises(ValueError):
                anchor('w', layers, ['raw'])

    def test_no_arbitrary_source(self):
        for choices in ([], ['raw', 'raw'], ['raw', 'other'], [None]):
            with self.subTest(choices=choices), self.assertRaises(ValueError):
                anchor('w', ('plain',), choices)
        for w, layer in [('w', ''), (None, 'plain')]:
            with self.assertRaises(ValueError):
                anchor(w, (layer,), ['x'])
