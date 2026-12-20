"""A later text stream cannot acquire an earlier stream's key on resegmentation."""
from importlib.util import find_spec as _find_spec
from unittest import SkipTest as _SkipTest

if _find_spec("compiler.frontends.un_pdf") is None:
    raise _SkipTest("compiler.frontends.un_pdf is not integrated on this branch")

from compiler.frontends.un_pdf import adapter
from glcv import keys


def test_resegment():
    def stream(w):
        return ''.join(f'Article {i}\nThe parties shall {w} the provisions of this agreement.\n'
                       for i in range(1, 6)).encode()
    early, late = stream('review'), stream('apply')
    def replay(txt):
        rows = {}
        ex = dict(text=txt, page_map=[[1, 0, len(early)], [2, len(early), len(txt)]],
                  blank=[], pages=2, stream_pages=2, raw_sha256=adapter.sha(txt), replaced=0)
        rec = dict(id='unts-i-1', path='test.pdf', official_url='https://example.invalid/')
        adapter.emit(rows, rec, b'test', keys, 'r', ex=ex)
        return {x['segments'][0][1]: x.get('provision_key') for x in rows['node']
                if x['kind'] == 'provision'}
    a, b = replay(early+late), replay(early.replace(b'Article', b'Heading')+late)
    assert len(a) == 10 and len(b) == 5
    assert all(not pk or pk == a[offset] for offset, pk in b.items())
