"""A printed list of articles must not mint a second set of provisions."""
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.un_pdf") is None:
    raise _SkipTest("compiler.frontends.un_pdf is not integrated on this branch")

from compiler.frontends.un_pdf import adapter


def test_index_and_text():
    for title, word in [('List of Articles', 'Article'), ('Liste des articles', 'Article'),
                        ('Lista de articulos', 'Articulo')]:
        index = (title+'\n'+''.join(f'{word} {i}: Title {i}\n' for i in range(1, 6))).encode()
        body = ''.join(f'{word} {i}\nThe parties shall apply the provisions of this agreement.\n'
                       for i in range(1, 6)).encode()
        data = index + body
        spans = [(s, e) for k, s, e, _, _ in adapter.plan(data, [[1, 0, len(index)],
                 [2, len(index), len(data)]]) if k == 'provision']
        assert len(spans) == 5 and min(spans)[0] == len(index), spans
