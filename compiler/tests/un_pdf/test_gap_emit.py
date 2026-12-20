"""A detached initial must survive grouping into emitted provisions (FLAG-20268)."""
import unittest

from compiler.frontends.un_pdf import adapter, extract
from glcv import keys


class GapEmission(unittest.TestCase):
    def test_two_pages(self):
        for word in ('Artikel', 'Article', 'Articolo'):
            with self.subTest(word=word):
                labels = []
                raw = bytearray()
                for n in range(1, 10):
                    if n == 6:
                        raw.extend(b'\f')
                    title = word[0] + ' ' + word[1:] if n in (3, 8) else word
                    labels.append((f'{title} {n}', n))
                    raw.extend(f'            {title} {n}\nEach Party shall notify the other in writing.\n\n'.encode())
                out = {}
                adapter.emit(out, dict(id='gap', path='registered/gap.pdf'), b'fixture',
                             keys, 'r', ex=extract.split(bytes(raw)))
                self.assertEqual([(row['label_raw'], row['ext']['number'])
                                  for row in out['node'] if row['kind'] == 'provision'], labels)
