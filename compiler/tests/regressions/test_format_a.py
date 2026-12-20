"""Account for binary attachments and for words outside numbered paragraphs."""
import sys
from hashlib import sha256
from types import ModuleType

import pytest


@pytest.mark.parametrize("data", [b"%PDF-1.7\n%\xff\n", b"%PDF-1.4\n1 0 obj\n<<>>\nendobj\n%%EOF\n"])
def test_unread_pdf_document(data, monkeypatch):
    mod = pytest.importorskip('compiler.frontends.landprov.adapter')
    # An unread attachment cannot mint keys. Exercise the actual acquisition
    # and notread paths even when the adapter's integration pin is not on main.
    # Any attempt to generate an identity from these bytes must fail this test.
    ident = ModuleType(mod.__package__ + '.ident')
    ident.keys = object()
    monkeypatch.setitem(sys.modules, ident.__name__, ident)
    out = mod.build_act(dict(unit='x', licence='test'),
                        dict(act_id='sources', corpus_path='sources'), {'1.pdf': data})
    assert out['acquisition'][0]['media_type'] == 'application/pdf'
    assert out['notread'][0]['document'] == sha256(data).hexdigest()
    assert out['_stats']['nodes'] == 0
    assert not out.get('tree') and not out.get('node')
    assert out['notread'][0]['ext']['acquisition'] == out['acquisition'][0]['acquisition_id']


def test_pdf_words(monkeypatch):
    a = pytest.importorskip('compiler.frontends.pdffam.adapter')
    keys = pytest.importorskip('compiler.frontends.pdffam.idkeys')
    from glcv.bundle import Bundle
    from glcv.checks import Index, c02_roles
    text = b"1. Title.\nWords.\n2. Change.\nRegulation 3\namended\nText.\n3. Expiry.\n"
    monkeypatch.setattr(a.X, 'extract', lambda _: dict(text=text, pages=1, textless=[],
                                                     page_map=[[1, 0, len(text)]], page_info=[]))
    out = {}
    rec = dict(holding='x', path='a.pdf', retrieved_at='2026-12-01T00:00:00Z', work='w', expression='e', licence='test')
    a.emit(out, rec, b'%PDF-1.7', keys, 'test', 'xx')
    b = Bundle({})
    b.blobs = out['_blobs']
    b.tables = {k: v for k, v in out.items() if not k.startswith('_')}
    result = c02_roles(Index(b))
    assert result['den'] > 0 and result['ok'], result
