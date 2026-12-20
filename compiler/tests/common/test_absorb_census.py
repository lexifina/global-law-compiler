"""absorb_census: whole-generation absorption census for any family (generalised from repoact/census.py 8d7f21cc)."""
import gzip
import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from frontends.common import absorb_census as ac


def _shard(d: Path, trees):
    """trees: list of (unit_or_None, text, [(kind, a, b, parent_index)]) -> a shard folder."""
    (d / 'tables').mkdir(parents=True)
    (d / 'blobs').mkdir()
    rows = []
    for t, (unit, text, nodes) in enumerate(trees):
        data = text.encode()
        sha = hashlib.sha256(data).hexdigest()
        (d / 'blobs' / sha).write_bytes(data)
        root = dict(tree_id=f't{t}', node_key=f'n{t}-0', parent_key=None, kind='instrument',
                    segments=[[sha, 0, len(data), 0]], ext={'unit': unit} if unit else {})
        rows.append(root)
        keys = [root['node_key']]
        for i, (kind, a, b, par) in enumerate(nodes, 1):
            k = f'n{t}-{i}'
            rows.append(dict(tree_id=f't{t}', node_key=k, parent_key=keys[par], kind=kind,
                             segments=[[sha, a, b, 0]], label=None, heading=None))
            keys.append(k)
    with gzip.open(d / 'tables' / 'node.jsonl.gz', 'wt') as f:
        for r in rows:
            f.write(json.dumps(r) + '\n')


class Units(unittest.TestCase):
    def test_country(self):
        for u, c in [('2:eu', 'EU'), ('2:cr-gaceta', 'CR'), ('s:ar-b', 'AR'), ('l:cr', 'CR'),
                     ('br-tst', 'BR'), ('hr-vsrh', 'HR'), ('ecthr', '??'), ('2:', '??')]:
            self.assertEqual(ac.country(u), c, u)

    def test_unit_of(self):
        p = Path('/g/br-tst/s00')
        self.assertEqual(ac.unit_of({'ext': {'unit': '2:ee'}}, p), '2:ee')
        self.assertEqual(ac.unit_of({'ext': {'court': 'tr-danistay'}}, p), 'tr-danistay')
        self.assertEqual(ac.unit_of({'ext': None}, p, 'parent'), 'br-tst')
        self.assertEqual(ac.unit_of({}, p, 'l:jp'), 'l:jp')
        with self.assertRaises(ValueError):
            ac.unit_of({'tree_id': 'x'}, p)


class Rates(unittest.TestCase):
    def test_count_doc_priority(self):
        c = ac.count_doc(['signature', 'heading'], [], [])
        self.assertEqual((c['serious_high'], c['closing_only_high']), (1, 0))
        c = ac.count_doc(['signature'], ['x'], ['gap'])
        self.assertEqual((c['serious_high'], c['closing_only_high'], c['lost'], c['any_low']), (0, 1, 1, 1))

    def test_cp_upper(self):
        self.assertAlmostEqual(ac.cp_upper(0, 600), 1 - 0.025 ** (1 / 600), places=5)
        self.assertGreater(ac.cp_upper(3, 1000), 0.003)
        self.assertEqual(ac.cp_upper(0, 0), 1.0)

    def test_verdict(self):
        from collections import Counter
        ok = ac.verdict(Counter(documents=1000, serious_high=5, closing_only_high=20, lost=0))
        self.assertEqual(ok['accept'], dict(serious=True, lost=True, closing=True))
        small = ac.verdict(Counter(documents=100, serious_high=0))
        self.assertFalse(small['accept']['serious'])  # 100 documents: bound 3.6% > 0.5%
        bad = ac.verdict(Counter(documents=1000, serious_high=6, closing_only_high=21, lost=1))
        self.assertEqual(bad['accept'], dict(serious=False, lost=False, closing=False))


class RoleExtents(unittest.TestCase):
    @staticmethod
    def cases():
        def n(i, parent, kind, *segments):
            return dict(node_key=str(i), parent_key=str(parent) if parent is not None else None,
                        kind=kind, segments=list(segments))

        def t(a, b, role=None, text='x'):
            return [text, a, b, role]

        texts = {'x': b'123456789'}
        root = n(0, None, 'instrument', t(0, 9))
        head = n(3, 2, 'heading', t(2, 5))
        split = n(2, 1, 'provision', t(0, 2, 'lead_in'), t(5, 9, 'closing'))
        a = [root, n(1, 0, 'division', t(0, 9)), split, head]
        b = [root, n(1, 0, 'annex', t(0, 2)), n(2, 0, 'annex', t(2, 9)),
             n(3, 2, 'heading', t(2, 4)), n(4, 2, 'provision', t(6, 9, 'closing')),
             n(5, 4, 'heading', t(4, 6))]
        c = [root, n(1, 0, 'annex', t(0, 9)), n(2, 1, 'heading', t(0, 2)),
             n(3, 1, 'division', t(2, 9)), n(4, 3, 'heading', t(2, 5)), n(5, 3, 'provision', t(5, 9))]
        yield '84', a, texts, []
        yield '1006', b, texts, []
        yield '2000', c, texts, []
        yield 'sibling', a + [n(4, 1, 'provision', t(5, 7))], texts, ['overlap']
        hole = a[:2] + [n(2, 1, 'provision', t(0, 2, 'lead_in'), t(6, 9, 'closing')), head]
        yield 'hole', hole, texts, ['gap']
        yield 'separator', hole, {'x': b'12345 789'}, []
        yield 'control', hole, {'x': b'12345\x1c789'}, ['gap']
        yield 'range', a + [n(4, 0, 'paragraph', t(9, 10))], texts, ['range']
        yield 'utf8', a, {'x': '1é456789'.encode()}, ['encoding']
        both = [n(0, None, 'decision', t(0, 9), t(0, 9, None, 'y')),
                n(1, 0, 'reasoning', t(0, 9), t(0, 9, None, 'y')),
                n(2, 1, 'paragraph', t(0, 2, 'lead_in'), t(5, 9, 'closing', 'y')),
                n(3, 2, 'heading', t(2, 5), t(3, 5, None, 'y'))]
        yield 'multi', both, dict(texts, y=b'abcdefghi'), []
        yield 'disjoint-source', both + [n(4, 1, 'paragraph', t(1, 2, None, 'y'))], \
            dict(texts, y=b'abcdefghi'), []
        yield 'other-source', both + [n(4, 1, 'paragraph', t(4, 5, None, 'y'))], dict(texts, y=b'abcdefghi'), ['overlap']

    def test_intervals(self):
        for case, rows, texts, expected in self.cases():
            with self.subTest(case=case):
                self.assertEqual(ac.physical(rows, texts, owners='extent'), expected)


class Physical(unittest.TestCase):
    def test_role_holes(self):
        rows = [dict(node_key=i, parent_key=p, kind=k, segments=[['x', a, b, role]])
                for i, (p, k, a, b, role) in enumerate([
                    (None, 'instrument', 0, 90, None), (0, 'division', 0, 90, None),
                    (1, 'heading', 0, 10, None), (1, 'provision', 10, 50, 'lead_in'),
                    (3, 'paragraph', 50, 90, None)])]
        self.assertEqual(ac.own_spans(rows), [(0, 10, 'x'), (10, 50, 'x'), (50, 90, 'x')])
        # A grandchild can itself start with a lead-in; input needn't be preorder.
        rows[4]['segments'][0][2:] = [60, 'lead_in']
        rows.append(dict(node_key=5, parent_key=4, kind='point', segments=[['x', 60, 90, None]]))
        rows[1:] = reversed(rows[1:])
        self.assertEqual(ac.physical(rows, 'x', b'a'*90), [])
        rows[1]['segments'][0][1] = 61
        self.assertEqual(ac.physical(rows, 'x', b'a'*90), ['gap'])
        rows[1]['segments'][0][1] = 60
        rows.append(dict(node_key=6, parent_key=1, kind='note', segments=[['x', 80, 90, None]]))
        self.assertEqual(ac.physical(rows, 'x', b'a'*90), ['overlap'])

    def test_role_hull_per_text(self):
        rows = [dict(node_key=i, parent_key=i-1, kind='paragraph', segments=segs)
                for i, segs in enumerate([
                    [['x', 0, 20], ['y', 0, 30]], [['x', 0, 20], ['y', 0, 30]],
                    [['x', 15, 20, 'closing'], ['y', 5, 10, 'lead_in']],
                    [['x', 2, 15], ['y', 10, 20]]])]
        self.assertEqual(ac.own_spans(rows), [(0, 2, 'x'), (0, 5, 'y'), (2, 15, 'x'),
                                              (5, 10, 'y'), (10, 20, 'y'), (15, 20, 'x'), (20, 30, 'y')])

    def run_phys(self, text, nodes, owners='own'):
        data = text.encode()
        sha = 'x'
        rows = [dict(node_key='r', parent_key=None, kind='instrument', segments=[[sha, 0, len(data), 0]])]
        keys = ['r']
        for i, (kind, a, b, par) in enumerate(nodes, 1):
            rows.append(dict(node_key=f'k{i}', parent_key=keys[par], kind=kind, segments=[[sha, a, b, 0]]))
            keys.append(f'k{i}')
        return ac.physical(rows, sha, data, owners=owners)

    def test_nested_container_is_not_overlap(self):
        # header [0,9] holds two notes; the old kind rule would flag 'overlap'
        nodes = [('header', 0, 9, 0), ('note', 0, 4, 1), ('note', 5, 9, 1), ('paragraph', 10, 13, 0)]
        self.assertEqual(self.run_phys('abcd efgh ijk', nodes), [])
        self.assertEqual(self.run_phys('abcd efgh ijk', nodes, 'kinds'), ['overlap'])

    def test_gap_and_overlap(self):
        self.assertEqual(self.run_phys('abcd efgh', [('paragraph', 0, 4, 0)]), ['gap'])
        self.assertEqual(self.run_phys('abcd efgh', [('paragraph', 0, 6, 0), ('paragraph', 4, 9, 0)]), ['overlap'])
        self.assertEqual(self.run_phys('abcd efgh', [('paragraph', 0, 4, 0), ('paragraph', 4, 99, 0)]),
                         ['gap', 'range'])

    def test_container_text_outside_children_is_owned(self):
        # article heading text before its paragraphs belongs to the article: no gap
        nodes = [('article', 0, 13, 0), ('paragraph', 5, 13, 1)]
        self.assertEqual(self.run_phys('Art. abcd efg', nodes), [])

    def test_root_over_several_texts(self):
        t1, t2 = b'one two', b'three'
        rows = [dict(node_key='r', parent_key=None, kind='instrument', segments=[['h1', 0, 7, 0], ['h2', 0, 5, 0]]),
                dict(node_key='a', parent_key='r', kind='article', segments=[['h1', 0, 7, 0]]),
                dict(node_key='b', parent_key='r', kind='article', segments=[['h2', 0, 3, 0]])]
        self.assertEqual(ac.physical(rows, {'h1': t1, 'h2': t2}), ['gap'])
        rows[2]['segments'] = [['h2', 0, 5, 0]]
        self.assertEqual(ac.physical(rows, {'h1': t1, 'h2': t2}), [])


class EndToEnd(unittest.TestCase):
    def test_scan_combine(self):
        with tempfile.TemporaryDirectory() as t:
            gen, out = Path(t) / 'gen', Path(t) / 'rep'
            _shard(gen / 's00', [('2:ee', 'Para 1. one\n', [('paragraph', 0, 12, 0)]),
                                 ('2:eu', 'abc def', [('paragraph', 0, 3, 0)])])
            _shard(gen / 'br-tst' / 's00', [(None, 'Ementa x', [('paragraph', 0, 8, 0)])])
            rels = ac.shards(gen)
            self.assertEqual(rels, ['br-tst/s00', 's00'])
            ac.scan(gen, 'br-tst/s00', out, 'c' * 40, 'courts', 'parent')
            ac.scan(gen, 's00', out, 'c' * 40, 'test')
            res = ac.combine(out, rels, 'c' * 40, gen)
            self.assertEqual(set(res['countries']), {'BR', 'EE', 'EU'})
            self.assertEqual(res['total']['documents'], 3)
            self.assertEqual(res['countries']['EU']['lost'], 1)
            ac.tables(out, res)
            cj = json.loads((out / 'countries.json').read_text())
            self.assertFalse(cj['countries']['EU']['accept']['lost'])
            self.assertTrue((out / 'units.tsv').read_text().startswith('units\t'))
            with self.assertRaises(ValueError):  # wrong commit
                ac.combine(out, rels, 'd' * 40, gen)


if __name__ == '__main__':
    unittest.main()
