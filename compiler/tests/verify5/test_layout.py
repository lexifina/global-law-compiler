"""Controls for the preserved-layout PDF profile and pre-draw inventory."""
from unittest import TestCase
from hashlib import sha256
from .layout import layer_result, population


class LayoutTests(TestCase):
    def test_layout(self):
        content = b' \r\n A\t \n\f \n\f e\xcc\x81  \f'
        data, spans, missing = layer_result(content, 4)
        self.assertEqual(data, ' \n A\t \n é  \n'.encode())
        self.assertEqual(spans, [[1, 0, 7], [3, 7, 13]])
        self.assertEqual(missing, [2, 4])

    def test_wholly_unread(self):
        self.assertEqual(layer_result(b'\r\n\f\t\f', 2), (b'', [], [1, 2]))

    def test_count_disagreement(self):
        for count in (None, 0, 1, True, 1.5):
            with self.assertRaises(ValueError):
                layer_result(b'X\fY\f', count)

    def setUp(self):
        self.rows = [dict(id=c, source_sha256=sha256(c.encode()).hexdigest(), path=c+'.pdf',
                          bytes=b, pages=1, text_bytes=b) for c, b in zip('acb', [2, 3, 4])]
        self.frozen = [[r['id'], r['path'], r['source_sha256']] for r in self.rows]

    def test_before_draw(self):
        self.rows[-1]['pages'] = None
        self.rows[-1].pop('text_bytes')
        self.rows[0]['text_bytes'] = 0
        self.assertEqual(population(self.frozen, self.rows, 3),
                         (['c'], {'a': 'no_text_layer', 'b': 'too_large'}))

    def test_changes_including_excluded(self):
        for patch in (dict(id='a'), dict(path='d.pdf'), dict(source_sha256='0'*64)):
            with self.assertRaises(ValueError):
                population(self.frozen, self.rows[:-1]+[dict(self.rows[-1], **patch)], 3)
        for r in (self.rows[1:], self.rows+self.rows[:1]):
            with self.assertRaises(ValueError):
                population(self.frozen, r, 3)

    def test_error_not_blank(self):
        for patch in (dict(pages=0), dict(text_bytes=None), dict(bytes=-1)):
            with self.assertRaises(ValueError):
                population(self.frozen, [dict(self.rows[0], **patch)]+self.rows[1:], 3)
