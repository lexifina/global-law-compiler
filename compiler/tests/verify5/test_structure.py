import unittest

from .coverage import ownership_errors
from .structure import anchors, review


VN = 'Nền\n## Điều 1. Phạm vi\nA\n## Điều 2.\nB\n'.encode()
KY = (b'9. Fees\nA\n10.\nNotice\n10. (1) Give notice.\n'
      b'11.\nRepeal\n11. The rules end.\n')
ZA = (b'# s. 89\nDUTIES\nAudit\n89. (1) Only.\n'
      b'Annual reports\n90 A body must report.\n')


class Structure(unittest.TestCase):
    def test_printed_offsets(self):
        self.assertEqual([(a.number, a.start) for a in anchors(VN)],
                         [(1, VN.index(b'##')), (2, VN.rindex(b'##'))])
        self.assertEqual([(a.number, a.start) for a in anchors(KY)],
                         [(9, 0), (10, KY.index(b'10.')), (11, KY.index(b'11.'))])
        self.assertEqual([(a.number, a.start) for a in anchors(ZA)],
                         [(89, 0), (90, ZA.index(b'Annual'))])

    def test_tiling_is_not_structure(self):
        for data in VN, KY, ZA:
            with self.subTest(data=data):
                pieces = [('t', 0, len(data), 'one')]
                self.assertFalse(ownership_errors({'t': data}, pieces, []))
                for kind, skip in [('preamble', 0), ('signature', 0), ('provision', 1)]:
                    issues = review('t', data, pieces, {'one': kind}, [])
                    self.assertEqual([r.anchor for r in issues], anchors(data)[skip:])
                    self.assertEqual({r.key for r in issues}, {'one'})

    def test_split_including_restarts(self):
        for data in VN + VN, KY, ZA:
            heads = anchors(data)
            cuts = [0] + [h.start for h in heads[1:]] + [len(data)]
            pieces = [('t', a, b, str(i)) for i, (a, b) in enumerate(zip(cuts, cuts[1:]))]
            kinds = {k: 'provision' for _, _, _, k in pieces}
            self.assertFalse(review('t', data, pieces, kinds, []))
        self.assertEqual(len(anchors(VN + VN)), 4)

    def test_marks_are_scoped(self):
        parts = [('t', 0, len(KY), 'p')]
        kinds = {'p': 'provision'}
        second = anchors(KY)[1]
        for mark in [('u', 0, len(KY)), ('t', second.start, second.start+1),
                     ('t', 0, second.start)]:
            self.assertEqual(len(review('t', KY, parts, kinds, [mark])), 2)
        self.assertEqual(len(review('t', KY, parts, kinds,
                                    [('t', second.start, second.end)])), 1)
        self.assertFalse(review('t', KY, parts, kinds, [('t', 0, len(KY))]))

    def test_multiple_pieces_same_owner(self):
        cut = ZA.index(b'Annual')
        parts = [('t', 0, cut, 'p'), ('t', cut, len(ZA), 'p'), ('u', cut, len(ZA), 'q')]
        self.assertEqual(len(review('t', ZA, parts, {'p': 'provision'}, [])), 1)
        self.assertEqual(len(review('t', ZA, [], {}, [])), 2)

    def test_references(self):
        for data in ['Theo Điều 1. Xem Điều 2.', '## Điều 2. Xem Điều 3.',
                     '## Điều 1 của luật\n## Điều 2 của luật',
                     '9. Fees\nSee regulation 10.\n10. (1) referred to above.',
                     '9. Fees\n10.\nNote\n11. (1) Text.',
                     '# s. 89\n89. (1) Read section 90 with section 91.',
                     '# s. 89\n89. (1) As in section\n90 of the Act.',
                     'Contents\n9. Fees\n10. Titles\n11. Repeal\n']:
            with self.subTest(data=data):
                self.assertFalse(anchors(data.encode()))
