import unittest
from hashlib import sha256
from .input import bind_errors, readable


class Input(unittest.TestCase):
    def setUp(self):
        self.raw = b'A\xcc\x80\r\n'
        self.text = b'\xc3\x80\n'
        self.h = sha256(self.raw).hexdigest()
        self.t = sha256(self.text).hexdigest()
        self.blobs = {self.h: self.raw, self.t: self.text}
        self.row = dict(id='l:a\tf', unit='l:a', file='f', path='/held/f',
                        source_sha256=self.h, tree_id='t:1')
        self.held = {'l:a\tf': ('/held/f', self.h)}
        self.tree = dict(tree_id='t:1', acquisition='a1', rendition='r', root_key='n', work='w')
        self.acq = dict(acquisition_id='a1', path='f', source_sha256=self.h,
                        holding='l:a', retrieved_from='file:/held/f')
        self.rend = dict(work='w', expression='current', rendition_id='r', text=self.t)
        self.root = dict(node_key='n', segments=[[self.t, 0, len(self.text), None]])
        self.tx = dict(text_sha256=self.t, source_sha256=self.h, acquisition='a1',
                       extractor='demo@1', method='as_received')

    def run_check(self):
        def key(expr, fmt, parts):
            return 'r' if (expr, fmt, parts) == ('current', 'marked_text', [(self.t, 'demo@1')]) else 'x'
        return set(bind_errors(self.row, self.tree, self.acq, self.rend, self.tx, self.root,
                               self.held, self.blobs.get, 'demo@1', key))

    def test_exclusion_order(self):
        tax = {self.h, sha256(b'\xff').hexdigest()}
        for raw, reason in ((None, 'not held'), (self.raw, 'tax profile'), (b'\xff', 'tax profile'),
                            (b'\xfe', 'not utf-8'), (self.text, None), (b'', None)):
            self.assertEqual(readable(raw, tax), reason)

    def test_valid(self):
        self.assertNotEqual(self.h, self.t)
        self.assertFalse(self.run_check())

    def test_bind_each_link(self):
        for row, field, error in ((self.acq, 'holding', 'acquisition'), (self.acq, 'path', 'acquisition'),
                                  (self.row, 'id', 'sample'), (self.tree, 'tree_id', 'sample'),
                                  (self.tree, 'acquisition', 'acquisition'), (self.tree, 'root_key', 'root'),
                                  (self.tx, 'source_sha256', 'text'), (self.tx, 'extractor', 'text'),
                                  (self.rend, 'expression', 'rendition'), (self.rend, 'work', 'rendition')):
            with self.subTest(field=field):
                old, row[field] = row[field], 'foreign'
                self.assertIn(error, self.run_check())
                row[field] = old

    def test_stale_mapping(self):
        self.held[self.row['id']] = ('/held/g', self.h)
        self.assertIn('held', self.run_check())
        self.held[self.row['id']] = ('/held/f', self.t)
        self.assertIn('held', self.run_check())

    def test_normalization_not_raw(self):
        self.blobs[self.h] = self.text
        self.assertIn('raw', self.run_check())
        self.blobs[self.h], self.blobs[self.t] = self.raw, self.raw
        self.assertIn('normalized', self.run_check())

    def test_cropped_root(self):
        self.root['segments'][0][2] -= 1
        self.assertIn('root', self.run_check())
