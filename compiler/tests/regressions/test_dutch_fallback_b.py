"""Dutch body citations must survive the no-family fallback, not resolve by guess."""
import pytest


@pytest.mark.parametrize('court', ['nl-crvb', 'nl-rvs'])
def test_body_citations_in_dutch_decision(tmp_path, monkeypatch, court):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out = {}
    row = dict(decision_id='a', fetched_at='2026-12-14T00:00:00Z')
    data = (b'<root><uitspraak><para>Zie ECLI:NL:RVS:2016:2120 en '
            b'artikel 9 van de wet.</para></uitspraak></root>')
    adapter.emit(out, court, row, 'a.xml', data, ident.Minter(), 'r')
    body = adapter.strip_markup(data).encode()
    refs = [body[a:b] for ref in out.get('reference', []) for _, a, b in [ref['span']]]
    assert b'ECLI:NL:RVS:2016:2120' in refs
    assert any(r.startswith(b'artikel 9') for r in refs)
