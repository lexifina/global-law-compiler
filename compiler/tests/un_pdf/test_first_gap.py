"""FLAG-20234–7. A conservative explicit gap is better than false ownership."""
from importlib.util import find_spec
import unittest

if find_spec('compiler.frontends.un_pdf') is None:
    raise unittest.SkipTest('requires un_pdf')
from compiler.frontends.un_pdf import adapter


class Boundaries(unittest.TestCase):
    def test_first(self):
        # OCR drops one I in the second heading, not evidence against the first.
        data = (b'Accord\n\nArticle premier\nChaque Partie contractante accorde les droits suivants.\n\n'
                b'Article I\nLes services seront exploites.\n\nArticle III\nAfin de prevenir les retards.\n\n'
                b'Article IV\nChaque Partie communique les renseignements.\n')
        rows = list(adapter.plan(data, [(1, 0, len(data))]))
        pos = data.index(b'Chaque Partie')
        k, _, _, info, _ = next(r for r in rows if r[1] <= pos < r[2])
        self.assertTrue(k == 'unparsed' or (k == 'provision' and info[1] == 1), rows)

    def test_restart(self):
        for first, second, wanted in [('premier', 'III', 'unparsed'), ('premier', 'II', 'note'),
                                      ('premier de cet accord', 'III', 'note')]:
            data = (f'Accord\n\nArticle {first}\nChaque Partie contractante accorde les droits suivants.\n\n'
                    f'Article I\nLes services seront exploites.\n\nArticle {second}\nAfin de prevenir les retards.\n\n'
                    'Article IV\nChaque Partie communique les renseignements.\n').encode()
            rows = list(adapter.plan(data, [(1, 0, len(data))]))
            self.assertEqual(next(k for k, s, e, *_ in rows if s <= data.index(b'Chaque') < e), wanted)
