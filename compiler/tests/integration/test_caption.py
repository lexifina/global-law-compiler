"""Closing text can mention its own address again after a caption."""
import unittest

if __package__:
    from .extent import after_label
    from .whole import expression
else:
    from extent import after_label
    from whole import expression


class LabelExtent(unittest.TestCase):
    def test_repeated_label_after_caption(self):
        data = '前\n§4. Scope\n# §4 applies'.encode()
        left = data.index(b'#')
        body = [('h', left, len(data))]
        caption = [('h', len('前\n'.encode()), left - 1)]
        expected = expression('. Scope\n# §4 applies')
        self.assertEqual(expression(after_label(data, body + caption, '§4')), expected)
        self.assertNotEqual(expression(after_label(data, body, '§4')), expected)

    def test_same_component_contract(self):
        with self.assertRaises(ValueError):
            after_label(b'1234', [('h', 1, 2), ('k', 2, 3)], '1')
        with self.assertRaises(ValueError):
            after_label(b'1234', [('h', 1, 2)], '1')
        with self.assertRaises(ValueError):
            after_label("前".encode(), [("h", 0, 1)], None)
        self.assertEqual(after_label(b'1234', [('h', 1, 2)], None), '2')
