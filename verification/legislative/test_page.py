"""Independent comparisons against a supplied text-layer reading."""
import unittest
from spot import sha
from page import inspect_pages


class PageTest(unittest.TestCase):
    def compare(self, **overrides):
        text = 'é\nZ\n'.encode()
        args = dict(original=b's', source_blob=b's', source_sha=sha(b's'),
                    text=text, text_sha=sha(text), pages=3,
                    reading='\ne\u0301 \t\r\n\f  \fZ\x07\f'.encode(),
                    mapping=[[1, 0, 3], [3, 3, 5]], blank=[2],
                    segments=[(0, 4, [1, 3]), (0, 3, [1, 1]), (3, 4, [3, 3])])
        return inspect_pages(**{**args, **overrides})

    def test_byte_map_with_empty_middle_and_end_on_page_break(self):
        self.assertEqual(self.compare(), (5, 3, 3))

    def test_layout_errors(self):
        for change in (dict(pages=2), dict(mapping=[[1,0,2],[3,2,5]]),
                       dict(blank=[]), dict(reading=b'x\f\fZ'),
                       dict(segments=[(0, 4, [1, 1])]), dict(segments=[])):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.compare(**change)

    def test_digest_checks_not_just_internal_consistency(self):
        for change in (dict(original=b't'), dict(source_sha=sha(b't')),
                       dict(text=b'y', text_sha=sha(b'y')), dict(text_sha=sha(b'y'))):
            with self.subTest(change=change), self.assertRaises(ValueError):
                self.compare(**change)
