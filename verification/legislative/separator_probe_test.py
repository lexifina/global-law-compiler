"""B1.3 inter-node regression for the shared replay routine, with an exact-byte oracle.

These are tests, not a replacement check. Run with compiler/tests on the import path.
The gap sits between two distinct own pieces in a UTF-8 rendition.
"""
from unittest import TestCase

from glcv.checks import replay_tree


class _Rendition:
    root = {'node_key': 'root'}
    children = {'root': [{'node_key': 'a'}, {'node_key': 'b'}]}

    def __init__(self, gap, left=b'A', right=b'B'):
        self.text = left + gap + right
        self.left, self.right = len(left), len(left) + len(gap)

    def text_bytes(self, t):
        assert t == 'text'
        return self.text

    def extent(self, root):
        return [('text', 0, len(self.text))]

    def own_pieces(self, node):
        return {'root': [], 'a': [('text', 0, self.left)],
                'b': [('text', self.right, len(self.text))]}[node['node_key']]


class TestSeparators(TestCase):
    def _case(self, gap, allowed=False, **kw):
        ix = _Rendition(gap, **kw)
        rebuilt, lost = replay_tree(ix, ix.root)
        self.assertEqual(rebuilt, {'text': ix.text})
        self.assertEqual(lost, [] if allowed else [('text', ix.left, ix.right)])

    def test_white_space(self):
        chars = ('\t\n\v\f\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005'
                 '\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000')
        self.assertEqual(len(set(chars)), 25)
        self._case(chars.encode(), True)
        self._case(b'\n' + ('\u2006\u2006 \u2006\u2006').encode() + b'\n\n', True)

    def test_rejections(self):
        for c in '\x1c\x1d\x1e\x1f\u200b\ufeff;\u0301Д':
            with self.subTest(cp=ord(c)):
                self._case((' \n' + c + '\t').encode())
        self._case(b'\xff')
        self._case(b'\xe2\x80', right=b'\x86B')
        self._case(b'\x86', left=b'A\xe2\x80')
        self._case('Д'.encode(), left=b'abc')

    def test_empty_and_ascii(self):
        self._case(b'', True)
        self._case(b'\t\r\n ', True)
