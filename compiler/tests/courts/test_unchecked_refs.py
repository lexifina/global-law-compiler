"""Distinguish untested holding, self identifiers, and complete legal locators."""
from compiler.frontends.courts import adapter
from compiler.frontends.courts import ident


def refs(tmp_path, monkeypatch):
    monkeypatch.setattr(adapter.inventory, "ROOT", str(tmp_path))
    ecli = 'ECLI:FR:CE:2021:123456.20210101'
    data = ('Vu les articles 1er et 29K du code civil. ' + ecli +
            '\n\nDECIDE :\nArticle 1er : rejet.').encode()
    out = {}
    adapter.emit(out, 'fr-ce', dict(decision_id='case', ecli=ecli, fetched_at='2026-12-14T00:00:00Z'), 'case.txt', data, ident.Minter(), 'r')
    return [(data[r['span'][1]:r['span'][2]], r['resolution']) for r in out['reference']]


def test_unknown_holding(tmp_path, monkeypatch):
    assert not [s for s, state in refs(tmp_path, monkeypatch) if state == 'not_held']


def test_keep_unresolved_citations(tmp_path, monkeypatch):
    rows = refs(tmp_path, monkeypatch)
    assert any(span == b'ECLI:FR:CE:2021:123456.20210101' for span, _ in rows)
    assert any(span.startswith(b'articles ') for span, _ in rows)
    assert {state for _, state in rows} == {'ambiguous'}
