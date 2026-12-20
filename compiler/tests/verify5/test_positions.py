import unittest
from .positions import match_members


class Occurrences(unittest.TestCase):
    def setUp(self):
        from hashlib import sha256
        self.data = [('/d/a', b'raw\r\n'), ('/d/b', b'raw\n'), ('/d/c', b'raw\n')]
        h = sha256(b'raw\n').hexdigest()
        self.rows = [dict(position=i+1, acquisition='acq'+str(i), path=path[3:],
                          duplicate_index=i, bytes=len(b), read=True, route='held', id='u',
                          file=path[3:], source_sha256=sha256(b).hexdigest(),
                          text_sha256=h, tree_id='t') for i, (path, b) in enumerate(self.data)]
        self.sources = [dict(acquisition=r['acquisition'], path=p, source_sha256=r['source_sha256'],
                             id='u', tree_id='t', shard='x/held') for (p, b), r in zip(self.data, self.rows)]

    def check(self):
        return match_members('u', '/d', self.data, self.rows, self.sources, 'x/held')

    def test_two_identical_and_one_normalized(self):
        self.sources.reverse()
        self.assertEqual([r[-1] for r in self.check()], [0, 1, 2])

    def test_drop(self):
        self.rows.pop()
        self.assertRaises(ValueError, self.check)

    def test_swap(self):
        self.rows[1:] = reversed(self.rows[1:])
        self.assertRaises(ValueError, self.check)

    def test_foreign(self):
        self.sources[-1]['path'] = '/f/c'
        self.assertRaises(ValueError, self.check)

    def test_alias(self):
        self.sources[2]['acquisition'] = self.rows[2]['acquisition'] = self.rows[1]['acquisition']
        self.assertRaises(ValueError, self.check)

    def test_route(self):
        self.rows[1]['route'] = 'emit'
        self.assertRaises(ValueError, self.check)

    def test_boolean(self):
        self.rows[1]['duplicate_index'] = True
        self.assertRaises(ValueError, self.check)

    def test_position(self):
        self.rows[0]['position'] = 2
        self.assertRaises(ValueError, self.check)

    def test_normalization(self):
        self.rows[0]['text_sha256'] = self.rows[0]['source_sha256']
        self.assertRaises(ValueError, self.check)

    def test_equal_content_path_exchange(self):
        self.rows[1]['path'], self.rows[2]['path'] = self.rows[2]['path'], self.rows[1]['path']
        self.assertRaises(ValueError, self.check)
