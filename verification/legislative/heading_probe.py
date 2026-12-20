"""Trailing-heading ownership controls, synthetic only. Not a B1 verdict.

Run beside structure_probe with compiler/tests on the search path. All
cases have a single text. Layout expectations are fixture annotations,
not detections: a quoted reference is not a new heading. Byte ownership
and the advisory scan alone do not certify any of these boundaries.
"""
import hashlib
import unittest

from structure_probe import B, review, sample


class HeadingControls(unittest.TestCase):
    def pair(self, prefix, tail, marker, expected):
        raw = (prefix + tail).encode()
        tx = hashlib.sha256(raw).hexdigest()
        start = raw.index(marker.encode())
        self.assertEqual(raw.count(marker.encode()), 1)
        self.assertEqual(start, len(prefix.encode()))
        observed = {}
        for split in (False, True):
            sm = sample([prefix, tail], split=split)
            ix = sm.ix['s']
            if split:
                ix.by_key['n1']['kind'] = 'heading'
            self.assertEqual(ix.b.blobs, {tx: raw})
            self.assertEqual(ix.extent(ix.by_key['root']), [(tx, 0, len(raw))])
            kinds = {k: n['kind'] for k, n in ix.by_key.items()}
            spans = [(*piece, k) for k, n in ix.by_key.items() for piece in ix.own_pieces(n)]
            owners = [k for t, a, b, k in spans if t == tx and a <= start < b]
            self.assertEqual(len(owners), 1)
            owner = owners[0]
            observed[split] = (owner, kinds[owner])
            self.assertIn((tx, start if split else 0, len(raw), owner), spans)
            self.assertEqual(sm.each(B._lost), (1, 1, []))
            self.assertTrue(B.C.c03_replay(ix)['ok'])
            self.assertEqual(review(tx, raw, spans, kinds, []), [])
        self.assertEqual([s for s, o in observed.items() if o == expected],
                         [expected[0] == 'n1'])

    def test_section_plus_two_lines(self):
        self.pair('Artículo 118. Inscripción.\n\n', 'Sección V\nTrámites\nEspeciales\n',
                  'Sección V', ('n1', 'heading'))

    def test_title_plus_one_line(self):
        self.pair('Article 1\nIt applies.\n\n', 'TITLE I\nScope\n', 'TITLE I', ('n1', 'heading'))

    def test_chapter_plus_one_line(self):
        self.pair('Artículo 46. Se publica.\n\n', 'CAPÍTULO II\nNotificación\n',
                  'CAPÍTULO II', ('n1', 'heading'))

    def test_quoted_reference(self):
        self.pair('Article 1\nUse the following citation:\n«See\n', 'TITLE I\nScope»\n',
                  'TITLE I', ('n0', 'provision'))


if __name__ == '__main__':
    unittest.main()
