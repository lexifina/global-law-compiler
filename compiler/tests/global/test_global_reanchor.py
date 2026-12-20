"""An in-bounds byte offset need not still point at the same printed label."""
import unittest
from compiler.ids import canon, keys, spans
from test_global_quote_owner import CASES


class Reanchor(unittest.TestCase):
    def test_after_fold(self):
        for frame, label in CASES.items():
            for source, folded, code in [('a\r\n', 'a\n', 'text_line_ends'),
                                         ('c\u030c', 'č', 'text_not_nfc')]:
                with self.subTest(frame=frame, code=code):
                    tail = '\u200f ' + label + '  '
                    with self.assertRaises(canon.IdentityError) as bad:
                        keys.text_key((source + tail).encode())
                    self.assertEqual(bad.exception.code, code)
                    text = folded + tail
                    data = text.encode()
                    key = keys.text_key(data)
                    i = len(folded) + 2
                    a, b = spans.chars_to_bytes(data, i, i + len(label))
                    self.assertEqual(spans.check_span((key, a, b), {key: data}), label.encode())
                    with self.assertRaises(canon.IdentityError) as cut:
                        spans.check_span((key, a - 2, b), {key: data})
                    self.assertEqual(cut.exception.code, 'span_utf8_boundary')
                    # A stale end remains a valid boundary but captures a space.
                    end = len((source + tail[:-2]).encode())
                    self.assertEqual(spans.check_span((key, a, end), {key: data}), label.encode() + b' ')
