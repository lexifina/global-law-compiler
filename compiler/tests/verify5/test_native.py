"""Adversarial controls for held AST to byte span review."""
import unittest

from .native import byte_interval, empty_witness, address


class NativeTests(unittest.TestCase):
    def test_byte_edges(self):
        self.assertEqual(byte_interval('e\u0301\r\nß'.encode(), 3, 4), (2, 3))
        for a, b in [(0, 1), (5, 4), (-1, 2), (2, 4), (1, 100)]:
            with self.assertRaises(ValueError):
                byte_interval('e\u0301\r\nß'.encode(), a, b)

    def test_heading_shifts_address_only_if_printed(self):
        doc = [dict(id=i, parent=p) for i, p in [('a', None), ('b', 'a'), ('c', 'a'), ('d', 'c')]]
        self.assertEqual(address(doc, 3, {'c'}), [1, 2, 2])
        self.assertEqual(address(doc, 3, {'a', 'c'}), [1, 3, 2])
        doc[1]['parent'] = 'd'
        with self.assertRaises(ValueError):
            address(doc, 3, {'c'})

    def test_markers(self):
        row = b'# Pt. 2 para. 4\n\n........\n'
        def test(data, label='Pt.2 para.4', state=True):
            return empty_witness(data, label, '', state, [], len(data))
        self.assertEqual(test(row), 'marker')
        for invalid in [test(row, state=False), test(row, 'Pt.2 para.40'), test(row+b'x'),
                        test(row.replace(b'.\n', b'!\n')), test(row.split(b'\n')[0])]:
            self.assertIsNone(invalid)

    def test_envelope_with_adjacent_note(self):
        row = b'# 19 First\n\nABC\n\nDEF\n\nNote'
        def test(kids, end=21, data=row):
            return empty_witness(data, '19', 'First', False, kids, end)
        kids = [(12, 15), (17, 20), (22, 26)]
        self.assertEqual(test(kids), 'envelope')
        for invalid in [test(kids, 19), test(kids[:1]), test(kids[1:]), test([]),
                        test(kids + [(12, 14)]), test(kids, data=row.replace(b'19', b'90')),
                        test(kids, data=row.replace(b'First', b'Third')), test(kids, 25),
                        test(kids, data=row.replace(b'\n\nNote', b'\n!Note'))]:
            self.assertIsNone(invalid)

    def test_number_inside_title_not_independent_number(self):
        row = b'# Article D5\n\ncontent'
        self.assertEqual(empty_witness(row, 'D5', 'Article D5', False, [(14, 21)], 21), 'envelope')
        self.assertIsNone(empty_witness(row, 'D', 'Article D5', False, [(14, 21)], 21))
