"""Paired source controls for an advisory supplement to B1.3, not a verdict.

Requires compiler/tests on the search path, including verify5.structure and
an installed glcv.structure_review proposal. All texts are synthetic.
"""
import hashlib
import unittest

from glcv import baseline as B
from glcv.bundle import Bundle
from verify5.structure import review


VN = ('Lời mở đầu\n', '## Điều 1. Mục tiêu\nA\n', '## Điều 2. Phạm vi\nB\n')
KY = ('9. Transit\nAn item.\n', '10.\nNew scope\n10. (1) A.\n',
      '11.\nFiling\n11. (1) B.\n', '12.\nDates\n12. C.\n')
ZA = ('# s. 89\nNotice\n89. (1) At noon.\n', 'Annual returns\n90 A return is due.\n')


def sample(parts, kind='provision', split=False, marks=(), quality='ok', aliases=1):
    data = ''.join(parts).encode()
    tx = hashlib.sha256(data).hexdigest()
    root = dict(tree_id='t', node_key='root', kind='instrument', segments=[[tx, 0, len(data)]])
    tree = dict(tree_id='t', root_key='root')
    children = []
    start = 0
    for i, part in enumerate(parts if split else [''.join(parts)]):
        stop = start + len(part.encode())
        children.append(dict(node_key=f'n{i}', parent_key='root', tree_id='t', ord=i+1,
                             kind=kind if i == 0 else 'provision', quality=quality,
                             segments=[[tx, start, stop]]))
        start = stop
    rows = [dict(document=doc, reason=reason, span=[tx if same else 'other', a, b])
            for doc, reason, same, a, b in marks]
    store = Bundle({}, {'tree': [tree], 'node': [root, *children], 'notread': rows,
                        'text': [dict(text_sha256=tx)]}, {tx: data})
    smap = [dict(id='id', shard='s', tree_id='t') for _ in range(aliases)]
    return B.Sample({'sample': ['id']}, smap, {'s': store})


def collect(sm):
    from glcv.structure_review import collect as supplement
    return supplement(sm, review)


class StructureTest(unittest.TestCase):
    def test_tiling_alone(self):
        for parts, kind in [(VN, 'preamble'), (VN, 'provision'), (KY, 'provision'), (ZA, 'provision')]:
            for split in [True, False]:
                sm = sample(parts, kind, split)
                self.assertEqual(sm.each(B._lost), (1, 1, []))
                self.assertTrue(B.C.c03_replay(sm.ix['s'])['ok'])

    def pair(self, parts, kind, numbers):
        # Both stores reconstruct exactly the same bytes even when a peer disappears.
        clean, flat = sample(parts, kind, True), sample(parts, kind)
        self.assertEqual(clean.ix['s'].b.blobs, flat.ix['s'].b.blobs)
        a, b = collect(clean), collect(flat)
        self.assertEqual(a['candidates'], [])
        for result in (a, b):
            self.assertEqual((result['status'], result['texts']), ('review', 1))
            self.assertNotIn('pass', result)
        self.assertEqual([r['number'] for r in b['candidates']], numbers)
        for r in b['candidates']:
            self.assertEqual((r['tree'], r['key'], r['shard']), ('t', 'n0', 's'))
            i = len(parts) - len(numbers) + numbers.index(r['number'])
            self.assertEqual(r['start'], len(''.join(parts[:i]).encode()))
            self.assertIn(r['text'], flat.ix['s'].b.blobs)

    def test_vn_preamble(self):
        self.pair(VN, 'preamble', [1, 2])

    def test_vn_provision(self):
        self.pair(VN, 'provision', [2])

    def test_ky_provision(self):
        self.pair(KY, 'provision', [10, 11, 12])

    def test_za_provision(self):
        self.pair(ZA, 'provision', [90])

    def test_ky_za_preamble(self):
        for parts, numbers in ((KY, [9, 10, 11, 12]), (ZA, [89, 90])):
            with self.subTest(numbers=numbers):
                rows = collect(sample(parts, 'preamble'))['candidates']
                self.assertEqual([r['number'] for r in rows], numbers)

    def test_citations(self):
        for text in ('See Điều 1.\n', VN[1] + 'Theo Điều 2.\n',
                     KY[0] + 'See regulation 10.\n', ZA[0] + 'See section 90 for the rule.\n'):
            with self.subTest(text=text):
                self.assertEqual(collect(sample([text]))['candidates'], [])

    def test_mark_scope(self):
        a, b = len(ZA[0].encode()), len(''.join(ZA).encode())
        reason = 'layout_unrecognised'
        for mark, n in [(('n0', reason, True, a, b), 0), (('t', reason, True, a, b), 0),
                        (('n0', reason, False, a, b), 1), (('n0', reason, True, 0, a), 1),
                        (('other', reason, True, a, b), 1), (('n0', '', True, a, b), 1),
                        (('n0', reason, True, a, a+1), 1), (('n0', reason, True, a, b+1), 1)]:
            with self.subTest(mark=mark):
                result = collect(sample(ZA, marks=[mark], quality='parse_partial'))
                self.assertEqual(len(result['candidates']), n)
                self.assertNotIn('pass', result)

    def test_acquisition_aliases(self):
        r = collect(sample(KY, aliases=12))
        self.assertEqual((r['texts'], len(r['candidates'])), (1, 3))

    def test_uncomputed(self):
        for problem in ('absent blob', 'changed blob', 'no rows', 'missing tree', 'no pieces'):
            sm = sample(VN)
            ix = sm.ix['s']
            if problem == 'absent blob':
                ix.b.blobs.clear()
            elif problem == 'changed blob':
                ix.b.blobs[next(iter(ix.b.blobs))] = b'x'
            elif problem == 'no rows':
                sm.items.clear()
            elif problem == 'missing tree':
                ix.trees.clear()
            else:
                ix.tree_nodes.clear()
            with self.subTest(problem=problem):
                with self.assertRaises(ValueError):
                    collect(sm)


    def test_owner_scope(self):
        a, b = len(ZA[0].encode()), len(''.join(ZA).encode())
        for kind, quality, doc, left, expected in (
                ('provision', 'ok', 'n0', a, [90]),
                ('provision', 'unread', 'root', a, [90]),
                ('provision', 'parse_partial', 'n0', a, []),
                ('unparsed', 'ok', 'n0', a, [89]),
                ('unparsed', 'ok', 't', 0, [])):
            with self.subTest(kind=kind, quality=quality, doc=doc):
                mark = (doc, 'layout_unrecognised', True, left, b)
                sm = sample(ZA, kind=kind, quality=quality, marks=[mark])
                self.assertEqual([r['number'] for r in collect(sm)['candidates']], expected)

    def test_bad_binding(self):
        for problem in ('unmapped', 'absent text', 'wrong root', 'duplicate owner',
                        'truncated root', 'overlap', 'outside', 'gap', 'no result'):
            with self.subTest(problem=problem):
                sm = sample(KY, split=True)
                ix = sm.ix['s']
                root, first, second, *_ = ix.tree_nodes['t']
                if problem == 'unmapped':
                    sm.items.append(('missing', []))
                elif problem == 'absent text':
                    ix.texts.clear()
                elif problem == 'wrong root':
                    ix.trees['t']['root_key'] = 'n0'
                elif problem == 'duplicate owner':
                    second['node_key'] = first['node_key']
                elif problem == 'truncated root':
                    root['segments'][0][2] -= 3
                elif problem == 'overlap':
                    first['segments'][0][2] += 3
                elif problem == 'outside':
                    first['segments'][0][1] = -1
                elif problem == 'gap':
                    root['segments'][0].append('lead_in')
                    root['segments'][0][2] = 1
                    first['segments'][0][1] = 5
                with self.assertRaises(ValueError):
                    if problem == 'no result':
                        from glcv.structure_review import collect as supplement
                        supplement(sm, lambda *a: None)
                    else:
                        collect(sm)


if __name__ == '__main__':
    unittest.main()
