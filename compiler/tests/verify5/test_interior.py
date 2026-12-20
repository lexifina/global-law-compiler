"""Synthetic reviewer fixtures for repeated internal item starts, UTF-8 bytes."""
import unittest

from .interior import chain


class TestInterior(unittest.TestCase):
    def test_year_after_period(self):
        text = '主张：1.其他事实与理由说明。2.2001年变更。'
        self.assertEqual(chain(text.encode(), 17),
                         [17+len(text.split(m)[0].encode()) for m in ('1.', '2.')])

    def test_labels_after_non_bmp(self):
        text = '𠀀： （一）例举第一种情形；（二）另行列举第二项；（三）简述。'
        self.assertEqual(chain(text.encode(), 0),
                         [len(text.split(m)[0].encode()) for m in ('（一', '（二', '（三')])

    def test_exclusions(self):
        for text in ['1.已经编号的该段主文。2.次项。',
                     '值：1.24吨，说明如下。2.40吨。',
                     '项：1、短；2、短。',
                     '项：1、另行列举第一种情形；3、缺项。',
                     '项：1、另行列举第一种情形；2）异体。']:
            with self.subTest(text=text):
                self.assertEqual(chain(text.encode(), 0), [])

    def test_encoding(self):
        with self.assertRaises(UnicodeDecodeError):
            chain(b'\xff', 31)
