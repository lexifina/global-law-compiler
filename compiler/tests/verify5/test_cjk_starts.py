"""Triage repeated printed starts even if one owner tiles every byte."""
import unittest

from .structure import anchors, review


ART = ('第一章　总则\n\n第九条　内容。\n\n第十条　内容。\n第十一条　内容。\n'
       '第二十条　内容。\n第二十一条　内容。').encode()
NOTICES = ('发文\n\n一九八三年三月十日國發[1983] 14号\n\n正文\n'
           '发文\n一九八三年三月十五日国发[1983] 9号\n\n正文\n').encode()


class CJKStarts(unittest.TestCase):
    def test_numbers_and_ranges(self):
        rows = anchors(ART)
        self.assertEqual([r.number for r in rows], [9, 10, 11, 20, 21])
        self.assertEqual(ART[rows[-1].start:rows[-1].end].decode(), '第二十一条')
        rows = anchors(NOTICES)
        self.assertEqual([r.number for r in rows], [14, 9])
        self.assertEqual(NOTICES[rows[1].start:rows[1].end].decode(), '国发[1983] 9号')

    def test_silent(self):
        for src, hits in [(ART, 4), (NOTICES, 1)]:
            with self.subTest(hits=hits):
                owner = [('t', 0, len(src), 'a')]
                kinds = {'a': 'provision'}
                self.assertEqual(len(review('t', src, owner, kinds, [])), hits)
                self.assertEqual(review('t', src, owner, kinds, [('t', 0, len(src))]), [])
                cuts = [0] + [r.start for r in anchors(src)[1:]] + [len(src)]
                spans = [('t', a, b, str(a)) for a, b in zip(cuts, cuts[1:])]
                self.assertEqual(review('t', src, spans,
                                        {k: 'provision' for *_, k in spans}, []), [])

    def test_references_and_invalid_sequences(self):
        for s in ['第一条规定\n第二条规定', '见第一条　\n第二条　', '第一条　\n第十一条　',
                  '第九九条　\n第一十条　\n第十一条　',
                  '国发[1983] 14号\n\n国发[1983] 9号\n',
                  '一九八三年三月十日國發[1983] 14号文件\n\n一九八三年三月十五日国发[1983] 9号\n']:
            self.assertEqual(anchors(s.encode()), [], s)
