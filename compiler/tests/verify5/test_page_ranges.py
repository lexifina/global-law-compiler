"""Per-node printed page ranges on independent text-layer boundaries."""
import unittest

from .page_ranges import Layer, inspect_sample


def fixture():
    raw = dict(id='a', source_sha256='f', text_sha256='t', raw_sha256='r',
               pages=4, pm=[[2, 0, 3], [4, 3, 10]], blank=[1, 3], text_bytes=10)
    text = dict(acquisition='q', source_sha256='f', text_sha256='t',
                page_map=raw['pm'], ext=dict(stream_sha256='r', pages=4, blank_pages=[1, 3]))
    rend = dict(rendition_id='m', text='t', ext=dict(acquisition='q', source_work='w:un/a'))
    tree = dict(tree_id='tr', rendition='m', root_key='k')
    node = dict(tree_id='tr', node_key='k', kind='instrument', segments=[['t', 0, 10, None]],
                ext=dict(page=[2, 4]))
    return [[r] for r in (raw, text, rend, tree, node)]


class PageTests(unittest.TestCase):
    def setUp(self):
        self.args = fixture()
        self.layer = Layer(self.args[0][0])

    def test_end_exclusive(self):
        self.assertEqual(self.layer.bounds([['t', 0, 3, None]]), [2, 2])
        self.assertEqual(self.layer.bounds([['t', 3, 4, None]]), [4, 4])

    def test_split_crossing_blank(self):
        self.assertEqual(self.layer.bounds([['t', 0, 1, None], ['t', 5, 6, None]]), [2, 4])

    def test_spans(self):
        for seg in ([], [['u', 0, 5, None]], [['t', 5, 5, None]], [['t', -1, 1, None]],
                    [['t', 4, 11, None]], [['t', 2, 4, None], ['t', 3, 5, None]]):
            with self.assertRaises(ValueError):
                self.layer.bounds(seg)

    def test_page_partition(self):
        for field, value in [('blank', [1]), ('pm', [[2, 0, 3], [4, 4, 10]]),
                             ('pm', [[4, 0, 2], [2, 2, 10]]), ('text_bytes', 12)]:
            with self.assertRaises(ValueError):
                Layer(dict(self.args[0][0], **{field: value}))

    def test_ok(self):
        result = inspect_sample(*self.args)
        self.assertEqual((result['correct'], result['nodes'], result['pages']), (1, 1, 4))

    def test_mismatch_or_missing(self):
        for ext in ({'page': [1, 4]}, {}, {'page': [2, 4.0]}):
            self.args[-1][0]['ext'] = ext
            result = inspect_sample(*self.args)
            self.assertEqual(result['correct'], 0)
            self.assertEqual(result['errors'][0]['expected'], [2, 4])

    def test_binding(self):
        for j, key in [(1, 'source_sha256'), (1, 'page_map'), (2, 'text'), (3, 'rendition'),
                       (3, 'root_key'), (4, 'tree_id')]:
            args = fixture()
            args[j][0][key] = 'other'
            with self.assertRaises(ValueError):
                inspect_sample(*args)

    def test_no_empty_or_duplicate(self):
        for j in range(len(self.args)):
            for n in (0, 2):
                args = fixture()
                args[j] *= n
                with self.assertRaises(ValueError):
                    inspect_sample(*args)
