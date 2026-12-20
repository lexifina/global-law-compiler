"""Black-box adversaries for the release join. Synthetic, not minted IDs."""
import unittest

if __package__:
    from .whole import Snapshot, expression, differences, span_ok, provision_shape, acquisition_errors, churn
else:
    from whole import Snapshot, expression, differences, span_ok, provision_shape, acquisition_errors, churn


class Integration(unittest.TestCase):
    def setUp(self):
        self.e = expression('A\u0301\u00a0B')
        self.one = ('p:1', self.e, 'Á B', 'w:a', 's1')

    def test_normalisation_and_framing(self):
        self.assertEqual(self.e, expression(' \tÁ\u2002B\r'))
        self.assertNotEqual(self.e, expression('Á\x1cB'))
        self.assertNotEqual(self.e, expression('ÁB'))
        self.assertEqual(self.e, 'e:5c5f78e29d349030f3bb4ddd52d91c6d086827bfe709fd577977c34acf53b381')

    def test_citation_survives_rebuild_and_amendment(self):
        new = ('p:1', expression('C'), 'C', 'w:a', 's1')
        for rows in [[self.one], [self.one, new]]:
            s = Snapshot(rows, [('legacy', 'p:1')], [])
            self.assertFalse(s.errors)
            self.assertEqual(s.cite('p:1', self.e), 'Á B')
            for key in ['legacy', 'n:1', 'p:2']:
                self.assertRaises(KeyError, s.cite, key, self.e)

    def test_same_words_not_same_provision(self):
        other = ('p:2', self.e, 'Á B', 'w:b', 's1')
        self.assertFalse(Snapshot([self.one, other], [], []).errors)
        self.assertIn('two mints', Snapshot([self.one, other[:3]+self.one[3:]], [], []).errors)
        self.assertIn('reused', Snapshot([self.one, self.one[:3]+other[3:]], [], []).errors)

    def test_graph_and_bad_text(self):
        damaged = ('p:2', self.e, 'C', 'w:b', 's2')
        s = Snapshot([self.one, damaged], [('x','p:1'), ('x','p:2'), ('y','p:3')],
                     [('p:1','p:2'), ('p:2','p:1'), ('p:3','p:2')])
        self.assertEqual(s.errors, {'expression', 'alias', 'cycle', 'dangling'})
        self.assertRaises(KeyError, s.cite, 'p:2', self.e)

    def test_cross_parser_and_byte_boundaries(self):
        self.assertEqual(differences(('a','b','c','d'), ('e','b','g','h')),
                         ['structure', 'text', 'version'])
        b = 'å'.encode()
        self.assertTrue(span_ok(b, 0, 2))
        for i,j in [(0,1),(1,2),(-1,2),(2,0),(0,3)]:
            self.assertFalse(span_ok(b, i, j))

    def test_branch_local_placeholders_are_not_public_keys(self):
        for key in ['p:uk-abcdef01234567890123', 'p:l:x-0123456789abcdef0123',
                    'p:abcdefu01', 'n:' + '1'*64, None]:
            self.assertFalse(provision_shape(key))
        self.assertTrue(provision_shape('p:abcdefg12'))

    def test_shared_bytes_not_shared_acquisition(self):
        a = ('q:1', ('h', 'path1'), ('public', 'date1'))
        b = ('q:1', ('h', 'path2'), a[2])
        c = ('q:2', b[1], b[2])
        self.assertFalse(acquisition_errors([a, a, c]))
        self.assertEqual(acquisition_errors([a, b, c]), {'q:1'})
        self.assertEqual(acquisition_errors([a, (a[0], a[1], ('unknown', 'date1'))]), {'q:1'})

    def test_churn_only_on_overlap(self):
        old = {'a': 'p:1', 'b': 'p:2', 'c': 'p:3'}
        new = {'d': 'p:4', 'c': 'p:3', 'a': 'p:5'}
        self.assertEqual(churn(old, new), (2, 1, 1, 1))
