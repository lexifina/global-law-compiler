import unittest
from frontends.common.bundle_shape import shape_issues


class Shape(unittest.TestCase):
    def setUp(self):
        self.b = dict(branch='lane', commit='a'*40, harness='b'*40, identity='c'*40,
                      eligible=['x'], sample=['x'], store=['s'], source_map='map', seed=0)

    def test_ready(self):
        self.assertEqual(shape_issues(self.b, {'s': self.b}), ())
        self.assertEqual(shape_issues(self.b), ())

    def test_wrong_wire_types(self):
        for k, v in [('store', 's'), ('source_map', {'path':'map'}), ('identity', None),
                     ('commit', 'deadbee'), ('eligible', 'file'), ('sample', [1]),
                     ('seed', True), ('store', ['s', 's']), ('branch', '')]:
            with self.subTest(field=k):
                self.assertIn(k, shape_issues(dict(self.b, **{k:v})))

    def test_missing(self):
        self.assertEqual(len(shape_issues({})), 9)

    def test_nested_only(self):
        self.assertEqual(shape_issues(self.b, {'s': {'pins': self.b}}), ('commit:s',))

    def test_shadow(self):
        manifest = dict(self.b, pins={'commit':'d'*40})
        self.assertEqual(shape_issues(self.b, {'s': manifest}), ('pins:s',))

    def test_incomplete_set(self):
        self.assertEqual(shape_issues(self.b, {'other': self.b}), ('stores',))
