"""A reference can point to a real blob but not the one read by its tree."""
import unittest

if __package__:
    from .evidence import check
else:
    from evidence import check


class Edges(unittest.TestCase):
    def setUp(self):
        self.data = {'first': b'xyz', 'second': 'xé'.encode()}

    def edge(self, route, span):
        return check(route, span, self.data.get)

    def test_no_owner_or_different_layer(self):
        self.assertEqual(self.edge(None, ['first', 0, 3]), 'unbound')
        self.assertEqual(self.edge({'second'}, ['first', 0, 3]), 'layer')
        self.assertEqual(self.edge({'first'}, ['first', 0, 3]), 'ok')

    def test_no_blob_or_split_scalar(self):
        self.assertEqual(self.edge({'missing'}, ['missing', 0, 3]), 'bytes')
        self.assertEqual(self.edge({'second'}, ['second', 0, 2]), 'bounds')
        self.assertEqual(self.edge({'second'}, ['second', 1, 3]), 'ok')
