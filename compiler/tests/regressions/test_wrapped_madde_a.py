"""Line breaks before Turkish gazette article numbers are not boundaries."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec("compiler.frontends.repoact") is not None, "requires repoact frontend")
class WrappedGazette(unittest.TestCase):
    def _paths(self, gap):
        from compiler.frontends.repoact import adapter
        from glcv import keys
        doc = 'Merkez Yönetmeliği\n'
        for i, title in enumerate(('Kuruluş', 'Amaç', 'Yürürlük'), 1):
            doc += f'{title}\nMadde{gap}{i} – Bu Yönetmelik uygulanır.\n'
        act = 'gazette/2003/04/08/example/text'
        row = dict(unit='n:tr', act=act, path=act + '.txt', work='w:n:tr/' + act,
                   expression='current', holding='n:tr', retrieved_from='file:/fixture/test.txt',
                   retrieved_at='2026-12-15T00:00:00Z')
        out = {}
        adapter.emit(out, row, doc.encode(), keys, 'test')
        return [n['ext']['path'] for n in out['node'] if n['kind'] == 'provision']

    def test_flat(self):
        self.assertEqual(self._paths(' '), [['art:1'], ['art:2'], ['art:3']])

    def test_wrap(self):
        self.assertEqual(self._paths('\n'), [['art:1'], ['art:2'], ['art:3']])
