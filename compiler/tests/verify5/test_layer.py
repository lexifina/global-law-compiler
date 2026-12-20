"""Controls for the text-layer PDF profile; no rendering or character guesses."""
from hashlib import sha256
from unittest import TestCase
from .layer import pages, layer_errors


def digest(b):
    return sha256(b).hexdigest()


class LayerTests(TestCase):
    def setUp(self):
        self.h = digest(b'held')
        self.layer = b'\r\n e\xcc\x81\x01X\t \r\n\n\f\t\r\n\f\nB\r\tC\x7f\xff\f'
        self.text = ' é X\nB\n\tC \ufffd\n'.encode()
        self.row = dict(text_sha256=digest(self.text), acquisition='a', source_sha256=self.h,
                        method='text_layer', offset_unit='utf8-bytes', page_map=[[1, 0, 6], [3, 6, 15]],
                        ext=dict(textless=[2], pages=3))
        self.blank = dict(document=self.h, reason='no_text_layer', at={'page': 2}, span=None)

    def check(self, *, layer=None, records=None, **kw):
        return layer_errors(self.layer if layer is None else layer, self.h, 3,
                            [dict(self.row, **kw)], [self.blank] if records is None else records,
                            {'a': {'source_sha256': self.h}}, {digest(self.text): self.text}.get)

    def test_form_feed_and_utf8_bytes(self):
        self.assertEqual((self.text, [[1, 0, 6], [3, 6, 15]], [2]), pages(self.layer))
        self.assertEqual([], self.check())

    def test_only_blank(self):
        marks = [dict(self.blank, at={'page': i}) for i in [1, 2]]
        self.assertEqual([], layer_errors(b'\f\n\f', self.h, 2, [], marks, {}, {}.get))
        self.assertTrue(layer_errors(b'\f\n\f', self.h, 2, [], marks[:1], {}, {}.get))
        self.assertTrue(layer_errors(b'\f\n\f', self.h, 2, [self.row], marks, {}, {}.get))

    def test_wrong_mark(self):
        for patch in [dict(reason='other'), dict(at={'page': 3}), dict(document='elsewhere')]:
            with self.subTest(patch=patch):
                self.assertTrue(self.check(records=[dict(self.blank, **patch)]))
        self.assertTrue(self.check(records=[self.blank, self.blank]))

    def test_page_count_even_if_blank(self):
        self.assertTrue(self.check(layer=self.layer + b'\f'))
        self.assertTrue(self.check(ext=dict(pages=4, textless=[2])))

    def test_map(self):
        self.assertTrue(self.check(page_map=[[1, 0, 5], [3, 5, 15]]))
        self.assertTrue(self.check(page_map=[[1, 0, 6], [2, 6, 15]]))
        self.assertTrue(self.check(offset_unit='character'))

    def test_cropped_stream(self):
        t = self.text[:-1]
        self.assertTrue(layer_errors(self.layer, self.h, 3, [dict(self.row, text_sha256=digest(t))],
                                     [self.blank], {'a': {'source_sha256': self.h}}, {digest(t): t}.get))

    def test_crossed_acquisition(self):
        self.assertTrue(self.check(acquisition='b'))
        self.assertTrue(self.check(source_sha256=digest(b'other')))
        self.assertTrue(layer_errors(self.layer, self.h, 3, [self.row], [self.blank],
                                     {'a': {'source_sha256': digest(b'other')}}, {digest(self.text): self.text}.get))
