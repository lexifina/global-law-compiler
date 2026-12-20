"""An occurrence digest is not enough: ensure the persisted links describe that path."""
import unittest

if __package__:
    from .sidecar import check_links
else:
    from sidecar import check_links


class LinksTest(unittest.TestCase):
    def setUp(self):
        self.tree = [{'tree_id': 'in', 't': 'out'}]
        self.nodes = [dict(tree_id='in', node_key='root', parent_key=None, ord=1, kind='instrument'),
                      dict(tree_id='in', node_key='art', parent_key='root', ord=2, kind='provision')]
        self.keys = [dict(self.nodes[0], n='out:[]', t='out', path=[], parent_n=None),
                     dict(self.nodes[1], n='out:[2]', t='out', path=[2], parent_n='out:[]')]

    def check(self):
        return check_links(self.nodes[::-1], self.tree, self.keys, lambda t, path: f'{t}:{path}')

    def test_stale_links(self):
        self.assertEqual(self.check(), {})
        self.keys[1].update(parent_n='unrelated', path=[1, 2], kind='note')
        self.assertEqual(self.check(), {'parent_n': 1, 'path': 1, 'kind': 1})

    def test_duplicate_and_gap(self):
        self.keys[0] = self.keys[1]
        issues = self.check()
        self.assertEqual(issues['binding rows'], 1)
        self.assertEqual(issues['unjoined'], 1)

    def test_canonical_digest_and_cycle(self):
        self.keys[1]['n'] = 'out:[1, 2]'
        self.assertEqual(self.check(), {'n': 1})
        self.nodes[0].update(parent_key='art')
        self.assertEqual(self.check()['cycle'], 2)
