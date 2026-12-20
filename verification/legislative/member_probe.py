"""Opt-in source-member controls (synthetic), not a gate or a schema.

Run with repository root and compiler/tests on the import path. ``member``
and ``inventory`` are diagnostic labels only. The fixture knows independently
whether two paths occur in the reading order or are merely two acquisitions
of one text. No real samples. No replacement implementation of any check.
"""
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from glcv import baseline as B, checks as C
from glcv.bundle import Bundle
from compiler.ids import keys as I


class MemberControls(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory(dir='.')
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.inventory = inventory(self.base)

    def view(self, case, again=None):
        a = sample(self.inventory, case)
        b = sample(self.inventory, case if again is None else again)
        ix = a.ix['s']
        replay, _ = C.replay_tree(ix, ix.by_key[ROOT])
        return (sum(map(len, replay.values())), a.each(B._exact)[0], a.each(B._lost)[0],
                int(C.c03_sibling_overlap(ix)['ok']), int(C.c03_replay(ix)['ok']),
                a.each(B._keys(I, b.ix))[0])

    def test_different_bytes(self):
        self.assertEqual(self.view('different'), (2 * SIZE, 1, 1, 1, 1, 1))

    def test_alias(self):
        self.assertEqual(self.view('alias'), (SIZE, 1, 1, 1, 1, 1))

    def test_equal_members(self):
        self.assertEqual(self.view('equal'), (2 * SIZE, 1, 1, 1, 1, 1))

    def test_overlap(self):
        self.assertEqual(self.view('overlap')[2:4], (0, 0))

    def test_rerun_changing_shape(self):
        self.assertEqual(self.view('equal', 'collapsed')[-1], 0)

    def test_rerun_changing_labels(self):
        self.assertEqual(self.view('equal', 'reversed')[-1], 0)

    def test_missing_distinct_text(self):
        self.assertEqual(self.view('distinct_missing')[1], 0)

    def test_bad_binding(self):
        for case in ('collapsed', 'reuse', 'foreign', 'reversed', 'unlabelled', 'map_reuse'):
            with self.subTest(case=case):
                self.assertEqual(self.view(case)[1], 0)

    def test_gap_not_marked(self):
        self.assertEqual(self.view('gap')[2:5:2], (0, 0))

    def test_gap_marked(self):
        self.assertEqual(self.view('marked')[2:5:2], (1, 1))

    def test_gap_foreign_mark(self):
        self.assertEqual(self.view('foreign_mark')[2:5:2], (0, 0))


TID = 't:' + '1' * 64
ROOT = I.node_key(TID, [])
A = b'Section 1. A.\n'
SIZE = len(A)


def inventory(base):
    sources = {}
    for name, raw in [('one', A), ('two', A), ('other', b'Section 2. B.\n')]:
        p = base / name
        p.write_bytes(raw)
        sources[name] = (str(p), sha256(raw).hexdigest())
    return sources


def sample(sources, case):
    gap = case in ('gap', 'marked', 'foreign_mark')
    held = ['one'] if gap else ['one', 'two']
    if case in ('different', 'distinct_missing', 'overlap'):
        held[1] = 'other'
    # Independent reading order. For alias only, two paths supply one member.
    order = held[:1] if case == 'alias' else held
    man = {'sample': ['d'], 'inventory': [(i, m, *sources[m]) for i, m in enumerate(order, 1)]}
    blobs = {sources[m][1]: Path(sources[m][0]).read_bytes() for m in held}
    texts = [dict(text_sha256=h, source_sha256=h, method='as_received') for h in blobs]
    rows = []
    for m in held:
        path, h = sources['one' if case == 'map_reuse' else m]
        rows.append(dict(id='d', tree_id=TID, shard='s', path=path, source_sha256=h,
                         member='one' if case == 'alias' else m))
    emitted = list(order)
    if case in ('collapsed', 'distinct_missing'):
        emitted.pop()
    elif case == 'reversed':
        emitted.reverse()
    elif case == 'reuse':
        emitted[1] = 'one'
    elif case == 'foreign':
        emitted[1] = 'outside'

    def seg(m, start=0, end=SIZE, **opts):
        h = sources[m if m in held else 'two'][1]
        if case != 'unlabelled':
            opts['member'] = m
        return dict(text=h, start=start, end=end, **opts)

    spans = [seg(m) for m in emitted]
    children = spans + spans[:1] if case == 'overlap' else spans
    marks = []
    if gap:
        # First and last bytes are owned; [1, SIZE-1) is a non-blank interior gap.
        spans = [seg('one', end=1, role='lead_in'), seg('one', start=SIZE-1, role='closing')]
        children = []
        if case != 'gap':
            marks.append(dict(span=[sources['one'][1], 1, SIZE-1], document='d',
                              member='two' if case == 'foreign_mark' else 'one', reason='unread'))
    nodes = [dict(tree_id=TID, node_key=ROOT, ord=1, kind='instrument', segments=spans)]
    for i, s in enumerate(children, 1):
        nodes.append(dict(tree_id=TID, node_key=I.node_key(TID, [i]), parent_key=ROOT,
                          kind='provision', ord=i, segments=[s]))
    tables = dict(text=texts, tree=[dict(tree_id=TID, root_key=ROOT)], node=nodes, notread=marks)
    return B.Sample(man, rows, {'s': Bundle({}, tables, blobs)})


if __name__ == '__main__':
    unittest.main()
