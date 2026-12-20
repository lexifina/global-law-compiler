"""Hash-only control: no original bytes, no accessible derived text."""
import pytest
from glcv import checks
from glcv.bundle import Bundle

@pytest.mark.parametrize('digest,derived,ok',[
    ('a'*64,False,True), ('bad',False,False), ('a'*64,True,False),
])
def test_retention(digest,derived,ok):
    w=dict(date_basis='first_seen_absent',document='xx-test/1',reason='licence',
           observed_at='2026-03-01T00:00:00Z',text_retained=False)
    source=dict(source_sha256=digest,withdrawn=w,bytes=14)
    b=Bundle(manifest={},tables={'source':[source]})
    if derived:
        data=b'copy'
        h=checks.sha(data)
        b.tables['text']=[dict(source_sha256=digest,text_sha256=h)]
        b.blobs[h]=data
    ix=checks.Index(b)
    assert all(f(ix)['ok'] for f in (checks.c01_replacement,checks.c01_source_hash))==ok

@pytest.mark.parametrize('digest,retained,document,expected', [
    ('sha256:'+'b'*64, False, 'xx/1', True),
    ('wrong:'+'b'*64, False, 'xx/1', False),
    ('b'*64, True, 'xx/1', False),
    ('b'*64, False, 42, False),
])
def test_removed_source_control(digest,retained,document,expected):
    w=dict(date_basis='first_seen_absent', document=document, reason='licence',
           observed_at='2026-03-01T00:00:00Z', text_retained=retained)
    source=dict(source_sha256=digest,withdrawn=w,bytes=14)
    ix=checks.Index(Bundle(manifest={},tables={'source':[source]}))
    assert checks.c01_source_hash(ix)['ok'] == expected


def test_removed_source_derivative_alias():
    w=dict(date_basis='first_seen_absent',document='xx/1',reason='licence',
           observed_at='2026-03-01T00:00:00Z',text_retained=False)
    digest='b'*64
    source=dict(source_sha256=digest,withdrawn=w,bytes=14)
    data=b'copy'
    h=checks.sha(data)
    text=dict(source_sha256='sha256:'+digest,text_sha256=h)
    ix=checks.Index(Bundle(tables={'source':[source],'text':[text]},blobs={h:data}))
    assert not checks.c01_replacement(ix)['ok']
