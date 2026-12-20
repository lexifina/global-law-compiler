"""FLAG-20234–7. A conservative explicit gap is better than false ownership."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Boundaries(unittest.TestCase):
    def check(self, insert, target, trigger=6):
        text = b''
        for i in range(1, 11):
            text += f'Article {i}\n'.encode()
            if i == trigger:
                pos = len(text) + insert.index(target)
                text += insert
            text += b'\nEach State shall give effect to Article 4 of this Treaty.\n\n'
        rows = list(adapter.plan(text, [(1, 0, len(text))]))
        kind, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
        self.assertTrue(any(k == "provision" for k, *_ in rows))
        self.assertFalse(kind == 'provision' and info[1] == trigger, rows)

    def test_chapter(self):
        self.check(b'\nEach State shall notify the others.\n\n                  CHAPITRE VI.           DtFINITIONS\n', b'CHAPITRE')

    def test_control(self):
        data = b''.join(f'Article {i}\n\nSee Article 9 and CHAPITRE VI.\n\n'.encode()
                        for i in range(1, 11))
        rows = list(adapter.plan(data, [(1, 0, len(data))]))
        self.assertEqual([i[1] for k, _, _, i, _ in rows if k == 'provision'],
                         list(range(1, 11)))

    def test_titles(self):
        for word in ['CHAPITRE', 'CHAPTER', 'CAPÍTULO']:
            for title, wanted in [('DtFINITIONS', True), ('DEFINITIOnS', True),
                                  ('DEFINITIONS of TERMS', False), ('of TERMS', False),
                                  ('Not a heading', False), ('A or B', False)]:
                with self.subTest(word=word, title=title):
                    data = f'Article 1\nA rule.\n\n{word} VI.   {title}\n\nArticle 2\nAnother rule.\n'.encode()
                    rows = adapter.plan(data, [(1, 0, len(data))])
                    self.assertEqual(any(r[0] == 'heading' for r in rows), wanted)
