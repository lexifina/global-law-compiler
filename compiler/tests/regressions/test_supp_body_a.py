"""Japanese supplementary captions should not absorb a commencement sentence."""
import unittest


class Supplement(unittest.TestCase):
    def test_body_not_caption(self):
        try:
            from compiler.frontends.scripts import b1
        except ModuleNotFoundError as exc:
            if exc.name in ('compiler.frontends', 'compiler.frontends.scripts',
                            'pyarrow', 'pyarrow.parquet'):
                self.skipTest(str(exc))
            raise
        for caption, prefix in [('附則', ''), ('附則(平成24年9月3日規則第21号)', ''),
                                ('附則', '第一条 ')]:
            with self.subTest(caption=caption, prefix=prefix):
                sentence = 'この条例は、公布の日から施行する。'.encode()
                data = (caption + '\n' + prefix).encode() + sentence
                out = {'tree': []}
                b1.nodes(out, 't:' + '1'*64, data, '2'*64, b1.read_marks(b1.JA, data),
                         dict(unit='JP', act='A', file='x'), 'w:a')
                owners = {n['kind'] for n in out['node'] for s in n['segments']
                          if sentence in data[s[1]:s[2]]}
                self.assertNotIn('heading', owners)
                self.assertTrue(owners & {'provision', 'paragraph', 'text', 'body'}, owners)


if __name__ == '__main__':
    unittest.main()
