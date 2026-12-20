"""Join local occurrence manifests against a node projection, not just totals."""
from unittest import TestCase

if __package__:
    from .draft_projection import Projection
else:
    from draft_projection import Projection


def row(n, p, e, w='w:1', v='x:1', g='v2', **kw):
    return dict(generation=g, new_occurrence=n, provision_key=p, pexpr=e,
                work=w, version=v, **kw)


class DraftProjection(TestCase):
    def test_exact_join(self):
        r = row('n:1', 'p:1', 'e:1')
        index = Projection([r], 'v2')
        self.assertEqual(index.visit('n:1', 'w:1', 'x:1', 'p:1', 'e:1'), ())
        self.assertEqual(index.remaining, 0)

    def test_same_pair_set_swapped_targets(self):
        index = Projection([row('n:1', 'p:1', 'e:1'), row('n:2', 'p:2', 'e:2')], 'v2')
        self.assertEqual(index.visit('n:1', 'w:1', 'x:1', 'p:2', 'e:2'), ('p', 'e'))
        self.assertEqual(index.visit('n:2', 'w:1', 'x:1', 'p:1', 'e:1'), ('p', 'e'))
        self.assertEqual(index.remaining, 0)

    def test_same_pair_owner_and_version(self):
        i = Projection([row('n:1', 'p:2', 'e:1', w='w:2', v='x:2')], 'v2')
        self.assertEqual(i.visit('n:1', 'w:1', 'x:1', 'p:2', 'e:1'), ('work', 'version'))

    def test_missing_and_surplus(self):
        i = Projection([row('n:2', 'p:1', 'e:1'), row('n:1', 'p:1', 'e:1', g='v1'),
                        row(None, 'p:2', None, outcome='retired')], 'v2')
        self.assertEqual(i.visit('n:1', 'w:1', 'x:1', 'p:1', 'e:1'), ('absent',))
        self.assertEqual(i.remaining, 1)

    def test_ambiguous_and_settlement(self):
        r = row('n:1', None, 'e:1', outcome='ambiguous')
        s = row('n:1', 'p:2', 'e:1', outcome='settled')
        self.assertEqual(Projection([r], 'v2').visit('n:1', 'w:1', 'x:1', None, 'e:1'), ())
        self.assertEqual(Projection([r, s], 'v2').visit('n:1', 'w:1', 'x:1', 'p:2', 'e:1'), ())
        for rows in ([r, r], [s], [s, s], [r, s, s]):
            with self.assertRaises(ValueError):
                Projection(rows, 'v2')
