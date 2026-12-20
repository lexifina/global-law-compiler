"""FLAG-20220: evidentiary headings must not duplicate sibling text."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.taxast') is None:
    raise unittest.SkipTest('requires taxast checkout')

from compiler.frontends.taxast import bundle


class HeadingPartition(unittest.TestCase):
    def check_projection(self, kind, heading, body):
        text = 'a' * 64
        length = max(heading[1], body[1]) + 1

        def row(k, p, path, typ, interval=None, role=None):
            return dict(node_key=k, parent_key=p, path=path, kind=typ, ext={},
                        segments=[[text, *interval, role]] if interval else [])

        rows = [row('root', None, [], 'instrument'),
                row('p', 'root', [1], 'note', (0, length), 'envelope'),
                row('h', 'p', [1, 1], 'heading', heading, 'evidence'),
                row('b', 'p', [1, 2], kind, body, 'own')]
        result = bundle.core_segments(rows, text, length)
        h, b = result[2:]
        self.assertEqual(h['ext']['tax']['seg'], [[text, *heading, 'evidence']])
        self.assertEqual(b['ext']['tax']['seg'], [[text, *body, 'own']])
        for _, start, end, _ in h['segments']:
            for _, left, right, _ in b['segments']:
                self.assertLessEqual(min(end, right), max(start, left))
        self.assertTrue(any(i <= body[1] - 1 < j for _, i, j, _ in b['segments']))
        if heading[1] <= body[0]:
            self.assertTrue(any(i <= heading[0] < j for _, i, j, _ in h['segments']))

    def test_table_header(self):
        self.check_projection('table', (2, 122), (2, 224091))

    def test_heading_inside_paragraph(self):
        self.check_projection('paragraph', (14686, 14697), (14679, 14961))

    def test_touching_not_overlapping(self):
        self.check_projection('paragraph', (2, 122), (122, 290))
