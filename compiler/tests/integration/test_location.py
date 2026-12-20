"""Coincident address candidates require evidence on both acquisition routes."""
import unittest

if __package__:
    from .location import route_witness
else:
    from location import route_witness


def loc(holding, path):
    return dict(holding=holding, path=path, commit='1' * 40,
                source_sha256='2' * 64, bound=True, single=True)


class RouteWitness(unittest.TestCase):
    def setUp(self):
        stem = 'statutes-at-large/vol-104/pl-101-301'
        self.left = loc('2:us-sal-split', stem + '/text.md')
        self.right = loc('2:us-sal', stem + '.md')

    def test_explicit_publisher_path_transform_only(self):
        a, b = self.left, self.right
        self.assertEqual(route_witness(a, b), 'US SAL')
        self.assertEqual(route_witness(b, a), 'US SAL')
        for h, p in [('other', b['path']), (b['holding'], a['path']),
                     (b['holding'], b['path'].replace('301', '302'))]:
            self.assertIsNone(route_witness(a, loc(h, p)))
        for root in ['other', '../statutes-at-large', 'statutes-at-large//x']:
            self.assertIsNone(route_witness(loc(a['holding'], root + '/text.md'),
                                            loc(b['holding'], root + '.md')))

    def test_identical_paths_across_known_routes(self):
        p = 'accord/brussels-capital/2024/2025A04419/text.md'
        a, b = loc('n:be', p), loc('ast-inputs/belgium-law.git', p)
        self.assertEqual(route_witness(a, b), 'BE')
        for other in [a, loc('other', p), loc('n:be', p.upper()),
                      loc(b['holding'], p.replace('/text.md', '.md'))]:
            self.assertIsNone(route_witness(a, other))
        self.assertIsNone(route_witness({**a, 'path': ''}, {**b, 'path': ''}))

    def test_pins_and_binding(self):
        a, b = self.left, self.right
        for k, v in [('commit', '3' * 40), ('source_sha256', '4' * 64)]:
            self.assertIsNone(route_witness(a, {**b, k: v}))
            for bad in ['', None, v[:12], 'g' * len(v)]:
                self.assertIsNone(route_witness({**a, k: bad}, {**b, k: bad}))
        for k in ['single', 'bound']:
            self.assertIsNone(route_witness(a, {**b, k: False}))
            self.assertIsNone(route_witness({**a, k: False}, {**b, k: False}))
