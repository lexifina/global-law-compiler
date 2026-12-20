"""A decimal article sequence may use local digits."""
import unittest

from compiler.frontends.common.boundaries import Point, partition, split_points


class LocalNumbers(unittest.TestCase):
    def test_thai_sequence(self):
        lead = 'มาตรา ๑ ข้อบังคับนี้.\r\n'
        for end in ['มาตรา ๒ บทบัญญัติ.', 'มาตรา 2 บทบัญญัติ.']:
            text = lead + end
            parts = split_points(text, 'th', 'TH')
            self.assertEqual(parts, (Point(len(lead.encode()), 'provision'),))
            self.assertEqual(b''.join(text.encode()[a:b] for a, b, _ in partition(text, parts)), text.encode())

    def test_not_a_sequence(self):
        for text in ['มาตรา ๑ ข้อบังคับนี้.\nมาตรา ๓ กำหนด.',
                     'มาตรา ๑ ข้อบังคับนี้ มาตรา ๒ กำหนด.',
                     'มาตรา ๑ ข้อบังคับนี้.\n“มาตรา ๒ กำหนด.”',
                     'มาตรา ๑๐๐๐๐๐๐๐๐ ข้อบังคับนี้.\nมาตรา ๑ กำหนด.']:
            self.assertFalse(split_points(text, 'th', 'TH'))
