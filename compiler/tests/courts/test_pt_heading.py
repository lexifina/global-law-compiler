"""B1.7: preserve a matched procedure line across the former preview limit."""
import pytest


@pytest.mark.parametrize('width', [50, 60, 64, 100])
def test_pt_stj_procedure_heading(tmp_path, monkeypatch, width):
    from compiler.frontends.courts import adapter, ident
    monkeypatch.setattr(adapter.inventory, 'ROOT', str(tmp_path))
    out = {}
    row = dict(decision_id='a', fetched_at='2026-12-14T00:00:00Z')
    h = 'Acordam ' + 'a' * (width - 16) + ' Justiça'
    data = ('Resumo\n\n' + h + '\n\nTexto.').encode()
    adapter.emit(out, 'pt-stj', row, 'a.md', data, ident.Minter(), 'r')
    spans = [data[a:b] for n in out['node'] if n['kind'] == 'heading'
             for _, a, b, _ in n['segments']]
    assert h.encode() in spans


@pytest.mark.parametrize('court,prefix,tail', [
    ('de-bgh', 'Sondervotum ', ''),
    ('cz-us', 'Odlišné stanovisko ', ''),
    ('fr-cass', 'PAR CES MOTIFS ', ' Texte suivant.'),
])
def test_full_marker_stops_at_match(court, prefix, tail):
    from compiler.frontends.courts.families import family, jx
    marker = prefix + 'é' * 54 + ':'
    text = marker + tail + '\n\nBody.'
    assert jx.segment(text, family(court)['rules'])[0]['marker'] == marker
