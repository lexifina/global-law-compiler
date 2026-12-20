"""UAX #15 §1.4: NFC pieces need not make an NFC text stream."""
import unittest

from compiler.frontends.fmx import adapter


def sample(word):
    return ('<ACT> <ARTICLE><P>' + word + '</P></ARTICLE>'
            '<ARTICLE><P>Next</P></ARTICLE> </ACT>').encode()


class FmxJoin(unittest.TestCase):
    def check(self, source, expected):
        data = sample(source)
        stream, root, els, ext, *_ = adapter.parse(data)
        articles = [ext[e.i] for e in els if e.name == 'ARTICLE']
        self.assertEqual([stream[a:b] for a, b in articles],
                         [expected.encode(), b'Next'])
        self.assertEqual(stream, adapter.parse(sample(expected))[0])
        self.assertEqual((root.s, root.e), (0, len(stream)))

    def test_comment(self):
        self.check('a<!--x-->\u0302', 'â')

    def test_cdata(self):
        self.check('\u1100<![CDATA[\u1161]]>\u11a8', '각')

    def test_space_blocks_composition(self):
        self.check('a <!--x-->\u0302', 'a \u0302')

    def test_unsplit(self):
        self.check('a\u0302', 'â')
