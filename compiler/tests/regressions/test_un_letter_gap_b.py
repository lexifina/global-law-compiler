"""OCR spacing between initial and stem inside a corroborated run."""
from importlib.util import find_spec
import unittest


@unittest.skipUnless(find_spec('compiler.frontends.un_pdf'), 'requires un_pdf')
class LetterGap(unittest.TestCase):
    def test_inner_title(self):
        from compiler.frontends.un_pdf import adapter
        for word in ('Artikel', 'Article', 'Articolo'):
            for split in (False, True):
                with self.subTest(word=word, split=split):
                    data = b''
                    for i in range(1, 10):
                        title = word if i != 8 or not split else word[:1] + ' ' + word[1:]
                        if i == 8:
                            pos = len(data) + 12
                        data += f'            {title} {i}\nEach Party shall notify the other Party in writing.\n\n'.encode()
                    rows = list(adapter.plan(data, [(1, 0, len(data))]))
                    k, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
                    self.assertTrue((split and k == 'unparsed') or
                                    (k == 'provision' and info[1] == 8), (k, info))
