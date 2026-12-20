"""Distinguish untested holding, self identifiers, and complete legal locators."""
from compiler.frontends.courts import adapter
from compiler.frontends.courts.ident import Minter


def refs():
    ecli = 'ECLI:FR:CE:2021:123456.20210101'
    data = ('Vu les articles 1er et 29K du code civil. ' + ecli +
            '\n\nDECIDE :\nArticle 1er : rejet.').encode()
    out = {}
    adapter.emit(out, 'fr-ce', dict(decision_id='case', ecli=ecli, retrieved_at='2026-01-01T00:00:00Z'), 'case.txt', data, Minter(), 'r')
    return [(data[r['span'][1]:r['span'][2]], r['resolution']) for r in out['reference']]


def test_unknown_holding():
    assert not [s for s, state in refs() if state == 'not_held']


def test_full_locator():
    assert any(s.startswith(b'articles 1er et 29K') for s, _ in refs())
